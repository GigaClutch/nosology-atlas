# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`developmental_coordination_disorder`)
- **Assigned Agent:** `gemini`
- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.
- **Exact Output Path (write ONLY this file):** `outputs/developmental_coordination_disorder/04_hub_revised.json`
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
  "model_used": "claude-opus-5-6",
  "claim_spot_checks": [
    {
      "module_id": "validity_state_of_research",
      "claim": "The group-level motor deficit is well replicated: 129 studies showed a moderate to large generalized performance deficit [P-0DE0A6B52D], and balance scores were significantly worse than in typically developing peers (mean SMD 1.63; 95% CI 1.30 to 1.97) [P-09946C900C].",
      "cited_paper_id": "P-09946C900C",
      "verdict": "supported",
      "note": "The study count, effect description, SMD and interval all match the digest. The balance figure is for the Movement ABC balance subscale, and only 17 of the 31 reviewed studies were pooled."
    },
    {
      "module_id": "cross_cultural_demographic",
      "claim": "[P-ECDB382404]; overlapping sex intervals and differing methods argue against a cultural or biological reading of these gaps.",
      "cited_paper_id": "P-ECDB382404",
      "verdict": "overstated",
      "note": "The prevalence figures before this clause match, but the inference does not follow. Overlapping intervals leave a sex difference unresolved; they are not evidence against one. The digest gives no intervals for the regional figures and does not mention differing methods."
    },
    {
      "module_id": "treatment_landscape",
      "claim": "Motor-based interventions improve motor skills, with pooled estimates ranging from moderate (g = .63; 95% CI .31-.94) [P-55DDD2022C] to large (g = 1.00; 95% CI 0.48 to 1.52) [P-66D8DF00EB].",
      "cited_paper_id": "P-55DDD2022C",
      "verdict": "partially_supported",
      "note": "Both estimates match, but they are not the ends of the range: another review in the packet reports d = 1.06 with a wide spread [P-23946AECC6], and process-oriented therapy pooled at only 0.12 [P-CAEAED9C85]. The g = .63 is an immediate effect, which the draft does not say."
    },
    {
      "module_id": "historical_trajectory",
      "claim": "a small study found that adults with DCD still performed worse than matched controls across all motor tasks [P-35C4276D32]",
      "cited_paper_id": "P-35C4276D32",
      "verdict": "partially_supported",
      "note": "The group result matches. The draft omits that the 19 adults had diagnosed or self-reported DCD, and it presents a comparison of adults with controls as evidence on individual trajectories, although the digest describes no follow-up from childhood."
    },
    {
      "module_id": "biopsychosocial_balance",
      "claim": "extremely preterm birth carries a markedly higher rate (37.1% versus 5.5% in term-born controls) [P-958AB6634D]",
      "cited_paper_id": "P-958AB6634D",
      "verdict": "supported",
      "note": "Matches 85 of 229 and 19 of 344. The preterm group excluded children with neurodevelopmental disabilities, a qualifier worth adding, along with the adjusted OR of 7.92 (99% CI 3.69-17.20)."
    },
    {
      "module_id": "mainstream_vs_fringe",
      "claim": "a 'difference view' of dyspraxia as a positive aspect of identity [P-7F7790A63C]. Neither disputes that motor difficulty exists, so neither should be grouped with discredited ideas.",
      "cited_paper_id": "P-7F7790A63C",
      "verdict": "partially_supported",
      "note": "The difference view is reported accurately. The statement that neither account disputes motor difficulty carries no citation, and no digest entry says so; it is a reasonable reading that should be marked as the hub's own."
    },
    {
      "module_id": "evidence_quality_replication",
      "claim": "The motor-coordination GWAS (N = 4542) had no genome-wide significant result and its candidate genes need validation [P-587DC76DD6], so it neither identifies nor excludes a common-variant contribution.",
      "cited_paper_id": "P-587DC76DD6",
      "verdict": "supported",
      "note": "Sample size, null result and need for validation match, and the null is not read as evidence of absence. The genetics perspective also correctly says the study measured motor coordination and not diagnosed DCD."
    },
    {
      "module_id": "lived_experience_epistemic",
      "claim": "only 16% were confident that a physician would diagnose accurately and in time [P-BD5CE36208]",
      "cited_paper_id": "P-BD5CE36208",
      "verdict": "supported",
      "note": "Matches the figure for primary caregivers in an Australian survey of 494 people. The 494 covers all stakeholder groups, so the caregiver denominator is not known from the packet, and the country should be named here."
    }
  ],
  "disciplinary_balance_score": 82,
  "disciplinary_balance_note": "Sociology, phenomenology, philosophy and lived experience are used in substance, and the draft openly states that history, bioethics/law and critical psychiatry are absent. However, anthropology has two deep-extracted papers but no perspective and no explanation, although one of them, the meta-ethnography, carries much of the argument about participation.",
  "fringe_fairness_score": 86,
  "fringe_fairness_note": "The difference view and the stigma model are presented charitably and with their very small samples stated, and neither is given equal standing with the motor evidence. The overview then overstates the contrast by saying that motor trials do not ask about outcomes beyond movement, when the cited review measured participation and psychosocial outcomes.",
  "tier_consistency_score": 84,
  "tier_consistency_note": "The validity, controversy, cohesion, WEIRD and biopsychosocial figures I checked match the analytics, and the n = 44 denominator is stated. The weak points are inferential: overlapping intervals are treated as evidence against a difference, and a treatment range is given that omits a larger estimate cited elsewhere in the same hub.",
  "flagged_caveats": [
    "Overstated claim, cross_cultural_demographic. Replace 'overlapping sex intervals and differing methods argue against a cultural or biological reading of these gaps.' with 'the sex intervals overlap and no intervals are available here for the regional figures, so these data neither establish nor rule out real differences by sex or region.'",
    "Overstated claim, overview. Replace 'This \"difference view\" rests on very small samples, but it asks a question the motor trials do not: whether better movement scores are the outcome that matters most.' with 'This \"difference view\" rests on very small samples, but it sharpens a question that the trials only partly address through participation and psychosocial outcomes [P-66D8DF00EB]: whether better movement scores are the outcome that matters most.'",
    "Partially supported claim, treatment_landscape. Replace 'Motor-based interventions improve motor skills, with pooled estimates ranging from moderate (g = .63; 95% CI .31-.94) [P-55DDD2022C] to large (g = 1.00; 95% CI 0.48 to 1.52) [P-66D8DF00EB].' with 'Motor-based interventions improve motor skills. Pooled estimates include a moderate immediate effect (g = .63; 95% CI .31-.94) [P-55DDD2022C] and large effects (g = 1.00; 95% CI 0.48 to 1.52) [P-66D8DF00EB] and (d = 1.06, with a wide range across studies) [P-23946AECC6].' and add P-23946AECC6 to the citations array.",
    "Partially supported claim, historical_trajectory. Replace 'On individual trajectories, a small study found that adults with DCD still performed worse than matched controls across all motor tasks [P-35C4276D32]' with 'On persistence, a study of 19 adults with diagnosed or self-reported DCD found that they performed worse as a group than matched controls across all motor tasks [P-35C4276D32]'",
    "Partially supported claim, mainstream_vs_fringe. Replace 'Neither disputes that motor difficulty exists, so neither should be grouped with discredited ideas.' with 'As this hub reads them, neither denies that motor difficulty exists, and neither should be grouped with discredited ideas.'",
    "Treatment type: treatment_landscape never says that task-oriented therapy had a strong pooled effect (dw = 0.89) and process-oriented therapy a weak one (dw = 0.12) [P-CAEAED9C85]. This is the most practical finding in the packet and appears only in part, under the theories.",
    "Anthropology: 3 papers were surveyed and 2 deep-extracted [P-E0B3A3AE26] [P-90B089F56E], but there is no perspective and no statement that it was left out. Add one or explain the omission.",
    "The finding that about half of diagnoses persisted at two years [P-DAF4B34839] comes from a cohort in which 52 of 186 children had DCD. Losing the diagnosis may reflect improvement, measurement error or threshold effects, so it does not by itself show that the boundary is unstable.",
    "Causal wording: 'lower socioeconomic background also raises risk' [P-30BAFC5741] should read 'is also associated with higher risk', since the study is observational."
  ],
  "limitations": [
    "Same-model audit: the packet names claude-opus-5-6 as drafter of this hub, and the auditor is also a Claude model. The queue lists Gemini as author, but the cross-model independence the workflow intends was not achieved.",
    "Claims were checked against the digest only, not the original papers. Only 4 of the 44 deep extractions used full text.",
    "Several sociology, anthropology, philosophy and lived-experience entries rest on scout-written summaries, not the authors' own words [P-A35FC49F7E] [P-384E52A012] [P-7C30615EAA] [P-90B089F56E].",
    "Some extracted papers say little about DCD itself: one concerns a rolandic epilepsy EEG trait [P-16CA829EAB], one classifies dysgraphia [P-A1DFF66892] and one is a general encyclopedia entry [P-9ACA0F51E7]. They still count towards the biopsychosocial averages.",
    "89.8% of the 275 papers with known geography are from WEIRD settings, and first-person evidence comes from small interview samples."
  ]
}
```

---

## Prior Executive Hub Draft (`02_hub_draft.json`)
```json
{
  "model_used": "claude-opus-5-6",
  "revision_count": 0,
  "overview_md": "Developmental coordination disorder (DCD) has a well-replicated behavioural signature and an unsettled explanation. A meta-analysis of 129 studies found a moderate to large generalized performance deficit and proposed disrupted predictive control of action as a possible core [P-0DE0A6B52D]; a later synthesis of 100 papers still describes the neurocognitive basis as a matter of continued debate [P-2B1F1456F3]. This hub surveys 288 papers, of which 44 were deep-extracted. The corpus-derived Validity Index is 76.8 and the Controversy Index 53.2; both describe this literature, not the biological truth of the category.\n\nGroup differences do not settle where the boundary lies. Around half of children initially diagnosed with DCD kept the diagnosis at two-year follow-up in one cohort [P-DAF4B34839]. A UK study applying DSM-IV criteria, including impact on daily living, found a prevalence of 1.7% [P-30BAFC5741], whereas a meta-analysis pooled 5% [P-ECDB382404]. Swedish twin data attributed 70% (95% CI 35-83) of variation in DCD liability to genetic effects but also found genetic overlap with autism, prompting caution about diagnostic entities [P-14E00247C7]. The first genome-wide study of motor coordination (N = 4542) found no genome-wide significant variant [P-587DC76DD6]. That null does not show that common variants are unimportant.\n\nAcross the 44 deep-extracted papers, framing averages 45.7% biological, 31.3% psychological and 23.0% social. The split depends on who is asking: the 11 biological-approach papers average 68.7% biological content, and the 6 philosophical-approach papers average 20.5%. Risk evidence itself crosses these lines, since DCD is more common after extremely preterm birth [P-958AB6634D] and in families of lower socioeconomic background [P-30BAFC5741]. Discipline-level citation cohesion is 74.3 and approach-level cohesion 50.3. No history of psychiatry, bioethics or law, or critical psychiatry paper was surveyed, and the single psychopharmacology paper was not deep-extracted. Among 275 papers with known geography, 89.8% come from WEIRD settings, although studies from Hong Kong [P-90B089F56E] and Uzbekistan [P-9432F0AC3C] begin to widen the base.\n\nThe mainstream view, a neurodevelopmental motor disorder treatable with motor-based practice, has real support: 32 randomised trials gave a pooled gain in motor skills (g = 1.00; 95% CI 0.48 to 1.52), but no improvement in participation [P-66D8DF00EB]. That gap is where qualitative work presses hardest. Children describe a mismatch between their abilities and performance norms [P-E0B3A3AE26], and young adults describe activities that demand constant effort and bring stress and shame [P-7DFF9A642D]. Three UK doctors with dyspraxia went further, treating it as a positive part of identity [P-7F7790A63C]. This \"difference view\" rests on very small samples, but it asks a question the motor trials do not: whether better movement scores are the outcome that matters most.",
  "key_takeaways": [
    {
      "dimension_id": "validity_state_of_research",
      "takeaway": "The group-level motor deficit is well replicated: 129 studies showed a moderate to large generalized performance deficit [P-0DE0A6B52D], and balance scores were significantly worse than in typically developing peers (mean SMD 1.63; 95% CI 1.30 to 1.97) [P-09946C900C]. Mechanism is less secure, because deficits were often moderated by task type and difficulty [P-36ABBDC5BD] and the neurocognitive basis remains debated [P-2B1F1456F3]. The Validity Index of 76.8 is a corpus-derived indicator, not a measure of biological truth.",
      "citations": [
        "P-0DE0A6B52D",
        "P-09946C900C",
        "P-36ABBDC5BD",
        "P-2B1F1456F3"
      ]
    },
    {
      "dimension_id": "controversy_fault_lines",
      "takeaway": "One dispute is about the label: a 1995 paper asked whether DCD, clumsiness, developmental dyspraxia and sensory integrative dysfunction are equivalent [P-7C30615EAA], and Australian respondents in 2021 were still more familiar with 'dyspraxia' than with DCD [P-BD5CE36208]. A second concerns whether process-oriented therapy works, with one review recommending against it for motor performance [P-CAEAED9C85] and a later one calling the evidence inconclusive because few studies were included [P-66D8DF00EB]. The corpus-derived Controversy Index is 53.2.",
      "citations": [
        "P-7C30615EAA",
        "P-BD5CE36208",
        "P-CAEAED9C85",
        "P-66D8DF00EB"
      ]
    },
    {
      "dimension_id": "biopsychosocial_balance",
      "takeaway": "Over the 44 deep-extracted papers, content averages 45.7% biological, 31.3% psychological and 23.0% social; this describes how the papers frame DCD, not what causes it. Twin data support substantial heritability [P-14E00247C7], and extremely preterm birth carries a markedly higher rate (37.1% versus 5.5% in term-born controls) [P-958AB6634D], while lower socioeconomic background also raises risk [P-30BAFC5741]. A review holds that environmental risks probably interplay with genetic factors that are not yet sufficiently identified [P-FBFF9B56AE].",
      "citations": [
        "P-14E00247C7",
        "P-958AB6634D",
        "P-30BAFC5741",
        "P-FBFF9B56AE"
      ]
    },
    {
      "dimension_id": "historical_trajectory",
      "takeaway": "A 2007 review presents DCD as a long-recognised condition under a newer name [P-DE0AA6E355]. No history-of-psychiatry paper was surveyed, and only 1 deep-extracted paper predates 2000, so this corpus cannot support a claim about how biological or social framing has shifted. On individual trajectories, a small study found that adults with DCD still performed worse than matched controls across all motor tasks [P-35C4276D32], although about half of diagnosed children in another cohort no longer had the same diagnosis after two years [P-DAF4B34839].",
      "citations": [
        "P-DE0AA6E355",
        "P-35C4276D32",
        "P-DAF4B34839"
      ]
    },
    {
      "dimension_id": "interdisciplinary_interfaces",
      "takeaway": "DCD meets mental health at a consistent point: all six studies in one review found more anxiety and depression symptoms than in typically developing peers [P-2FDCDCE5BD]. Its interface with schools and clinics is weaker, since little is known about it among child healthcare and education professionals [P-6701E400C8]. Discipline-level citation cohesion is 74.3, but approach-level cohesion is 50.3, which suggests that ties between the broad approaches are looser than ties between individual disciplines.",
      "citations": [
        "P-2FDCDCE5BD",
        "P-6701E400C8"
      ]
    },
    {
      "dimension_id": "mainstream_vs_fringe",
      "takeaway": "Of the 44 deep-extracted papers, 28 were coded as mainstream consensus and 16 as active debate; none was coded as fringe. The main alternatives are a transdiagnostic account in which neurodivergent traits share one general factor plus condition-specific factors [P-525C9584B5] and a 'difference view' of dyspraxia as a positive aspect of identity [P-7F7790A63C]. Neither disputes that motor difficulty exists, so neither should be grouped with discredited ideas.",
      "citations": [
        "P-525C9584B5",
        "P-7F7790A63C"
      ]
    },
    {
      "dimension_id": "nosology_heterogeneity",
      "takeaway": "Diagnostic boundaries move with criteria and time: prevalence was 1.7% when DSM-IV criteria including daily-life impact were applied [P-30BAFC5741], and about half of initial diagnoses persisted at two years [P-DAF4B34839]. Genetic variance for autism spectrum disorders was partly shared with DCD, ADHD and tic disorder [P-14E00247C7]. Comorbid disorders also seem to contribute to verbal working memory findings attributed to DCD [P-A533F37BB1].",
      "citations": [
        "P-30BAFC5741",
        "P-DAF4B34839",
        "P-14E00247C7",
        "P-A533F37BB1"
      ]
    },
    {
      "dimension_id": "evidence_quality_replication",
      "takeaway": "The corpus is broad but shallowly read: 6.9% of the 288 surveyed papers are held in full text, and only 4 of the 44 deep extractions used full text. Reviewers advise caution about pooled motor effects because of varied methodological quality and large confidence intervals in some studies [P-23946AECC6]. The motor-coordination GWAS (N = 4542) had no genome-wide significant result and its candidate genes need validation [P-587DC76DD6], so it neither identifies nor excludes a common-variant contribution.",
      "citations": [
        "P-23946AECC6",
        "P-587DC76DD6"
      ]
    },
    {
      "dimension_id": "treatment_landscape",
      "takeaway": "Motor-based interventions improve motor skills, with pooled estimates ranging from moderate (g = .63; 95% CI .31-.94) [P-55DDD2022C] to large (g = 1.00; 95% CI 0.48 to 1.52) [P-66D8DF00EB]. The latter review found no improvement in participation and no statistically significant psychosocial effect [P-66D8DF00EB], which is not proof that such benefits are impossible. Evidence on video games is mixed [P-B57EBF6107], and methylphenidate was examined in only three studies in one review, which judged evidence on chemical supplements insufficient for a recommendation [P-CAEAED9C85].",
      "citations": [
        "P-55DDD2022C",
        "P-66D8DF00EB",
        "P-B57EBF6107",
        "P-CAEAED9C85"
      ]
    },
    {
      "dimension_id": "cross_cultural_demographic",
      "takeaway": "A meta-analysis pooled prevalence at 5%, with 7% in boys (95% CI 4%-10%) and 4% in girls (95% CI 3%-7%), and subgroup figures of 4% in Asia, 2% in Europe and 6% in North America [P-ECDB382404]; overlapping sex intervals and differing methods argue against a cultural or biological reading of these gaps. Of 275 surveyed papers with known geography, 89.8% are WEIRD and only 3 come from Sub-Saharan Africa. An Uzbek adaptation of an adult checklist still needs confirmed cut-off scores [P-9432F0AC3C].",
      "citations": [
        "P-ECDB382404",
        "P-9432F0AC3C"
      ]
    },
    {
      "dimension_id": "lived_experience_epistemic",
      "takeaway": "Ten young adults described the social environment as both a source of criticism and a source of support [P-7DFF9A642D], and a synthesis of 15 studies with children linked negative self-appraisal to a mismatch with performance norms [P-E0B3A3AE26]. Caregivers also doubt clinical recognition: only 16% were confident that a physician would diagnose accurately and in time [P-BD5CE36208]. The parent perspective has been described as often overlooked in research and practice [P-6F6B40F68F], and these qualitative samples are small.",
      "citations": [
        "P-7DFF9A642D",
        "P-E0B3A3AE26",
        "P-BD5CE36208",
        "P-6F6B40F68F"
      ]
    }
  ],
  "discipline_perspectives": [
    {
      "discipline": "psychiatry",
      "framing": "Psychiatry treats DCD as a neurodevelopmental disorder defined by impaired motor skill with functional consequences, and studies its co-occurring anxiety and depression symptoms [P-2FDCDCE5BD]. The 78 surveyed papers include 5 deep-extracted ones, averaging 56.0% biological, 30.6% psychological and 13.4% social content.",
      "primary_methods": "Systematic reviews and meta-analyses of clinical samples, standardized motor tests and intervention trials [P-66D8DF00EB] [P-09946C900C].",
      "blind_spots": "Pooled motor scores can look like recovery while participation is unchanged [P-66D8DF00EB]. A category-first approach also tends to hide how far the environment sets the threshold for impairment.",
      "key_citations": [
        "P-2FDCDCE5BD",
        "P-66D8DF00EB",
        "P-09946C900C",
        "P-DE0AA6E355",
        "P-23946AECC6"
      ]
    },
    {
      "discipline": "neuroscience",
      "framing": "Neuroscience frames DCD as a disturbance of anticipatory or predictive control, motor learning and cognitive control [P-36ABBDC5BD]. The 67 surveyed papers include 3 deep-extracted ones, averaging 70.0% biological, 27.3% psychological and 2.7% social content.",
      "primary_methods": "Case-control performance tasks and neuroimaging, combined through systematic review and meta-analysis [P-0DE0A6B52D] [P-2B1F1456F3].",
      "blind_spots": "Only fifteen neuroimaging studies appeared in one review of 106 [P-36ABBDC5BD]. Group-average brain differences do not say whether a given child is impaired in daily life, and social context is almost absent from this framing.",
      "key_citations": [
        "P-36ABBDC5BD",
        "P-0DE0A6B52D",
        "P-2B1F1456F3"
      ]
    },
    {
      "discipline": "genetics",
      "framing": "Genetics places DCD within a shared neurodevelopmental liability, with 70% (95% CI 35-83) of liability variation attributed to genetic effects in Swedish twins [P-14E00247C7]. The 6 surveyed papers include 3 deep-extracted ones, averaging 88.7% biological content, and one of those concerns an EEG trait in rolandic epilepsy, not DCD [P-16CA829EAB].",
      "primary_methods": "Twin modelling, linkage analysis and genome-wide association [P-587DC76DD6].",
      "blind_spots": "Heritability describes variation in a studied population and does not name mechanisms or rule out environmental effects. The available GWAS measured motor coordination, not diagnosed DCD, and was modest in size [P-587DC76DD6].",
      "key_citations": [
        "P-14E00247C7",
        "P-16CA829EAB",
        "P-587DC76DD6"
      ]
    },
    {
      "discipline": "clinical_psychology",
      "framing": "Clinical psychology focuses on what can be changed, especially task-oriented and cognitive strategies for learning everyday skills [P-CAEAED9C85] [P-FAF18FF9B2]. The 17 surveyed papers include 7 deep-extracted ones, averaging 42.1% biological, 43.6% psychological and 14.3% social content.",
      "primary_methods": "Intervention trials, meta-analyses and questionnaire validation [P-55DDD2022C] [P-9432F0AC3C].",
      "blind_spots": "Quality of life was measured as an outcome in only one of 41 reviewed articles [P-3A18716C65], so the field knows more about skill than about whether life improves.",
      "key_citations": [
        "P-CAEAED9C85",
        "P-FAF18FF9B2",
        "P-55DDD2022C",
        "P-9432F0AC3C",
        "P-3A18716C65",
        "P-525C9584B5"
      ]
    },
    {
      "discipline": "cognitive_psychology",
      "framing": "Cognitive psychology asks whether executive functions form part of DCD, and one review of 41 studies reports weaknesses in inhibitory control, working memory and planning [P-A533F37BB1]. The 17 surveyed papers include 4 deep-extracted ones, averaging 56.2% biological, 38.8% psychological and 5.0% social content.",
      "primary_methods": "Laboratory tasks, matched controls and systematic review [P-35C4276D32] [P-86E70E5A55].",
      "blind_spots": "Laboratory scores may absorb the effects of comorbid conditions [P-A533F37BB1], and evidence linking motor skill to executive function in DCD is limited [P-86E70E5A55].",
      "key_citations": [
        "P-A533F37BB1",
        "P-35C4276D32",
        "P-86E70E5A55",
        "P-FBFF9B56AE"
      ]
    },
    {
      "discipline": "developmental_psychology",
      "framing": "Developmental psychology reads DCD as a pathway in which early motor and play concerns can give way to academic, peer and self-esteem problems [P-DD6826B917]. The 34 surveyed papers include 4 deep-extracted ones, averaging 51.3% biological, 31.2% psychological and 17.5% social content.",
      "primary_methods": "Follow-up of diagnosed children, parent interviews and reviews of preterm cohorts [P-DAF4B34839] [P-DED390B36F].",
      "blind_spots": "Two-year follow-up [P-DAF4B34839] cannot describe adult life, and parents' retrospective accounts may differ from what children themselves would report.",
      "key_citations": [
        "P-DD6826B917",
        "P-DAF4B34839",
        "P-DED390B36F"
      ]
    },
    {
      "discipline": "epidemiology",
      "framing": "Epidemiology treats DCD as a countable condition whose rate depends on criteria and population, from 1.7% under strict UK criteria [P-30BAFC5741] to a pooled 5% [P-ECDB382404]. The 49 surveyed papers include 4 deep-extracted ones, averaging 55.0% biological, 20.0% psychological and 25.0% social content.",
      "primary_methods": "Population cohorts, controlled follow-up and prevalence meta-analysis [P-958AB6634D] [P-BAD222A1D8].",
      "blind_spots": "Counting cases assumes the threshold is already settled. Poor adult outcomes in a combined ADHD/DCD group (58% versus 13%) [P-BAD222A1D8] cannot be assigned to DCD alone.",
      "key_citations": [
        "P-30BAFC5741",
        "P-ECDB382404",
        "P-958AB6634D",
        "P-BAD222A1D8"
      ]
    },
    {
      "discipline": "public_health",
      "framing": "Public health frames DCD as a recognition and service problem: about half of 494 surveyed Australians knew the term [P-BD5CE36208]. The 5 surveyed papers include 4 deep-extracted ones, averaging 28.8% biological, 30.0% psychological and 41.2% social content.",
      "primary_methods": "Awareness surveys of families, teachers and clinicians, plus trial protocols [P-4D509656E9] [P-868175B4C7].",
      "blind_spots": "Awareness campaigns tend to assume that more diagnosis is beneficial, and do not test whether labelling helps the child. Surveys may also over-represent people already interested in the condition.",
      "key_citations": [
        "P-BD5CE36208",
        "P-4D509656E9",
        "P-868175B4C7",
        "P-6701E400C8",
        "P-DB7DCF2FA6"
      ]
    },
    {
      "discipline": "sociology",
      "framing": "Sociology locates much of the difficulty in stigma and institutions, as when parents saw impairments restricting children's participation in society [P-E5AADDA953]. Both surveyed papers were deep-extracted (n = 2), averaging 12.5% biological, 25.0% psychological and 62.5% social content.",
      "primary_methods": "Small interview studies with families, adults with dyspraxia and professionals [P-E5AADDA953] [P-A35FC49F7E].",
      "blind_spots": "Interviews cannot show how common stigma is or how much of the impairment it explains. With two studies, one of them a doctoral thesis, coverage is sparse.",
      "key_citations": [
        "P-E5AADDA953",
        "P-A35FC49F7E"
      ]
    },
    {
      "discipline": "phenomenology",
      "framing": "Phenomenological work describes DCD from within, as effort, stress, shame and also pleasure in daily activity [P-7DFF9A642D]. All 3 surveyed papers were deep-extracted, averaging 15.0% biological, 41.7% psychological and 43.3% social content.",
      "primary_methods": "In-depth interviews with small samples of parents, young adults and doctors [P-6F6B40F68F] [P-7F7790A63C].",
      "blind_spots": "Samples of 3 to 13 people give depth, not prevalence. Articulate adults and professionals may not speak for people with greater impairment or less access to diagnosis.",
      "key_citations": [
        "P-7DFF9A642D",
        "P-6F6B40F68F",
        "P-7F7790A63C"
      ]
    },
    {
      "discipline": "philosophy_of_psychiatry",
      "framing": "Philosophy of psychiatry asks what the label picks out, including whether DCD, clumsiness and dyspraxia are the same thing [P-7C30615EAA], and whether mental differences should count as disorders at all [P-9ACA0F51E7]. The 4 surveyed papers include 2 deep-extracted ones, averaging 34.0% biological, 33.0% psychological and 33.0% social content.",
      "primary_methods": "Conceptual analysis and comparison of terminology [P-7C30615EAA].",
      "blind_spots": "The general argument about mental disorder is not specific to DCD [P-9ACA0F51E7]. Conceptual work can also understate practical needs that a contested label still helps to meet.",
      "key_citations": [
        "P-7C30615EAA",
        "P-9ACA0F51E7"
      ]
    },
    {
      "discipline": "lived_experience",
      "framing": "Adults with DCD describe effects on care, education, employment and relationships, and often feel isolated and misunderstood [P-384E52A012]. The 2 surveyed papers include 1 deep-extracted one, so its 10.0% biological, 35.0% psychological and 55.0% social split describes a single study.",
      "primary_methods": "Qualitative interviews about adult life [P-384E52A012].",
      "blind_spots": "Ten participants cannot represent all adults with DCD [P-384E52A012]. No history of psychiatry, bioethics and law, or critical psychiatry paper was surveyed, so rights, consent and critiques of diagnosis are almost unheard here.",
      "key_citations": [
        "P-384E52A012"
      ]
    }
  ],
  "theory_comparisons": [
    {
      "theory_name": "Predictive-control (internal modelling) deficit",
      "tier": "mainstream_consensus",
      "core_claim": "DCD reflects impaired anticipatory control of movement, so that actions are planned and corrected less efficiently [P-0DE0A6B52D].",
      "evidence_status": "Meta-analysis of 129 studies supports the pattern and calls it a possible fundamental disruption [P-0DE0A6B52D], and a later review also reports anticipatory-control deficits [P-36ABBDC5BD]. Task type and difficulty often moderate performance, and most evidence compares groups and does not test causation.",
      "mainstream_response": "It is widely used as a leading hypothesis but not as a complete explanation; one review describes the deficits as probably multifactorial [P-FBFF9B56AE], and debate over the neurocognitive basis continues [P-2B1F1456F3].",
      "citations": [
        "P-0DE0A6B52D",
        "P-36ABBDC5BD",
        "P-FBFF9B56AE",
        "P-2B1F1456F3"
      ]
    },
    {
      "theory_name": "Task-oriented motor learning model",
      "tier": "mainstream_consensus",
      "core_claim": "Children with DCD improve when they practise the specific skills they need, more than when therapy targets presumed underlying processes [P-CAEAED9C85].",
      "evidence_status": "Task-oriented intervention had a strong pooled effect (dw = 0.89) [P-CAEAED9C85], and motor-based trials improved motor skills overall [P-66D8DF00EB]. Study quality varies [P-23946AECC6], and gains did not extend to participation [P-66D8DF00EB].",
      "mainstream_response": "One review recommends against process-oriented approaches for motor performance [P-CAEAED9C85]; a later one treats the comparison as inconclusive because few process-oriented studies were included [P-66D8DF00EB].",
      "citations": [
        "P-CAEAED9C85",
        "P-66D8DF00EB",
        "P-23946AECC6"
      ]
    },
    {
      "theory_name": "Shared neurodevelopmental liability and the N+4 model",
      "tier": "active_debate",
      "core_claim": "Neurodevelopmental conditions share a common underlying liability, with DCD traits represented alongside a general factor and condition-specific factors [P-525C9584B5].",
      "evidence_status": "A sample of 995 UK adults was best described by one general factor and four specific factors [P-525C9584B5], and twin data point to genetic overlap among childhood conditions [P-14E00247C7]. A bifactor fit describes trait covariance and does not by itself establish a single cause.",
      "mainstream_response": "Researchers in this line urge caution about diagnostic entities [P-14E00247C7], but DCD remains a separate category, and condition-specific factors are part of the model itself [P-525C9584B5].",
      "citations": [
        "P-525C9584B5",
        "P-14E00247C7"
      ]
    },
    {
      "theory_name": "Difference view of dyspraxia",
      "tier": "heterodox_minority",
      "core_claim": "Dyspraxia is a difference and can be a positive part of identity, not simply a medical deficit [P-7F7790A63C].",
      "evidence_status": "The view was reported by three UK foundation doctors [P-7F7790A63C], and a thesis sets lived experience against dominant biomedical conceptions [P-A35FC49F7E]. This is strong testimony about meaning, but far too narrow to show how widely the view is held.",
      "mainstream_response": "Mainstream accounts continue to stress functional impairment, such as adults being excluded from important daily activities [P-35C4276D32]. The two positions can coexist where support does not depend on describing the person as defective.",
      "citations": [
        "P-7F7790A63C",
        "P-A35FC49F7E",
        "P-35C4276D32"
      ]
    },
    {
      "theory_name": "Stigma and participation model",
      "tier": "active_debate",
      "core_claim": "Much of the burden arises where motor difficulty meets performance norms, stigma and unaccommodating settings [P-E5AADDA953] [P-E0B3A3AE26].",
      "evidence_status": "A meta-ethnography of 15 studies [P-E0B3A3AE26] and a pilot study of 8 parents [P-E5AADDA953] support the account. Qualitative designs cannot measure how much disability is social in origin.",
      "mainstream_response": "Clinical research records poorer social functioning in most studies [P-3A18716C65] but reports it as an effect of the disorder; the authors of the meta-ethnography want services to address social and attitudinal environments [P-E0B3A3AE26].",
      "citations": [
        "P-E5AADDA953",
        "P-E0B3A3AE26",
        "P-3A18716C65"
      ]
    },
    {
      "theory_name": "'Clumsy child' and pre-DCD labels",
      "tier": "historical",
      "core_claim": "Earlier terms such as clumsiness, developmental dyspraxia and sensory integrative dysfunction described overlapping groups of children, and may or may not be equivalent to DCD [P-7C30615EAA].",
      "evidence_status": "A conceptual paper questioned their equivalence and linked confusion across fields to the introduction of the DCD category [P-7C30615EAA]. The corpus contains no dedicated historical study, so the older concepts are seen only second-hand.",
      "mainstream_response": "A clinical review presents DCD as a newer name for a long-recognised condition and notes continuing variation in terms [P-DE0AA6E355]; every stakeholder group in an Australian survey was more familiar with 'dyspraxia' [P-BD5CE36208].",
      "citations": [
        "P-7C30615EAA",
        "P-DE0AA6E355",
        "P-BD5CE36208"
      ]
    }
  ]
}
```

---

# Independent Audit Bundle: Developmental Coordination Disorder (`developmental_coordination_disorder`)
- Status: `core_dsm_icd` | Drafter Model: `claude-opus-5-6` | Revision: `0` | Papers Surveyed: 288 | Deep Extracted: 44 | Research Depth: 92.2/100 (Comprehensive)
- Mechanical Gate: citations 223/223 (100.0%), verbatim quotes 45/45 (100.0%), missing_modules=[]

## Agent 5 Computed Analytics (Exact Ground Truth — Check All Draft Figures Against This)
```json
{"corpus_stats": {"total_papers": 288, "extracted_papers": 44, "extracted_full_text_count": 4, "full_text_count": 20, "abstract_only_count": 267, "metadata_only_count": 1, "full_text_pct": 6.9, "total_citations": 23964, "median_citations": 54.0, "median_sample_size": 298, "empirical_with_sample_n": 23, "year_min": 1995, "year_max": 2026, "unclassified_reference_edges": 301, "bps_framing_divergence": 51.8, "extracted_evidence_pyramid": {"qualitative": 7, "review_or_commentary": 4, "philosophical_conceptual": 2, "epidemiological_cohort": 11, "systematic_review": 8, "genetics_gwas": 2, "meta_analysis": 8, "rct": 2}}, "approach_counts_surveyed": {"biological": 152, "psychological": 68, "social": 59, "philosophical": 9}, "discipline_counts_surveyed": {"psychiatry": 78, "neuroscience": 67, "genetics": 6, "psychopharmacology": 1, "clinical_psychology": 17, "cognitive_psychology": 17, "developmental_psychology": 34, "epidemiology": 49, "public_health": 5, "sociology": 2, "anthropology": 3, "history_of_psychiatry": 0, "philosophy_of_psychiatry": 4, "phenomenology": 3, "bioethics_law": 0, "critical_psychiatry": 0, "lived_experience": 2}, "cross_discipline_cohesion_score": 74.3, "cross_discipline_resolved_links": 187, "approach_cohesion_score": 50.3, "isolated_disciplines": [], "self_citation_rates": {"psychiatry": 0.259, "neuroscience": 0.255, "genetics": 0.364, "cognitive_psychology": 0.2, "developmental_psychology": 0.625, "epidemiology": 0.125, "philosophy_of_psychiatry": 0.0, "lived_experience": 0.0}, "strongest_citation_bridges": [{"source_discipline": "neuroscience", "target_discipline": "developmental_psychology", "citation_share": 0.255, "count": 12}, {"source_discipline": "psychiatry", "target_discipline": "neuroscience", "citation_share": 0.222, "count": 12}, {"source_discipline": "neuroscience", "target_discipline": "psychiatry", "citation_share": 0.234, "count": 11}, {"source_discipline": "psychiatry", "target_discipline": "genetics", "citation_share": 0.185, "count": 10}, {"source_discipline": "psychiatry", "target_discipline": "developmental_psychology", "citation_share": 0.148, "count": 8}], "bps_denominator_note": "All BPS percentages (overall, by approach, by discipline, by era) and epistemic_distribution are computed STRICTLY over the 44 deep-extracted papers (NOT the 288 total surveyed works). Always report exact extracted n alongside BPS splits, and NEVER infer a trend from any era with n < 3.", "bps_denominator_n": 44, "bps_n_by_approach": {"philosophical": 6, "social": 12, "biological": 11, "psychological": 15}, "bps_n_by_discipline": {"lived_experience": 1, "sociology": 2, "psychiatry": 5, "philosophy_of_psychiatry": 2, "anthropology": 2, "public_health": 4, "clinical_psychology": 7, "phenomenology": 3, "cognitive_psychology": 4, "neuroscience": 3, "developmental_psychology": 4, "genetics": 3, "epidemiology": 4}, "bps_n_by_era": {"2015–Present": 28, "2000–2014": 15, "Pre-2000": 1}, "bps_overall": {"bio": 0.457, "psycho": 0.313, "social": 0.23}, "bps_by_approach": {"biological": {"bio": 0.687, "psycho": 0.225, "social": 0.088}, "psychological": {"bio": 0.483, "psycho": 0.39, "social": 0.127}, "social": {"bio": 0.337, "psycho": 0.267, "social": 0.396}, "philosophical": {"bio": 0.205, "psycho": 0.377, "social": 0.418}}, "bps_by_discipline": {"lived_experience": {"bio": 0.1, "psycho": 0.35, "social": 0.55}, "sociology": {"bio": 0.125, "psycho": 0.25, "social": 0.625}, "psychiatry": {"bio": 0.56, "psycho": 0.306, "social": 0.134}, "philosophy_of_psychiatry": {"bio": 0.34, "psycho": 0.33, "social": 0.33}, "anthropology": {"bio": 0.225, "psycho": 0.35, "social": 0.425}, "public_health": {"bio": 0.288, "psycho": 0.3, "social": 0.412}, "clinical_psychology": {"bio": 0.421, "psycho": 0.436, "social": 0.143}, "phenomenology": {"bio": 0.15, "psycho": 0.417, "social": 0.433}, "cognitive_psychology": {"bio": 0.562, "psycho": 0.388, "social": 0.05}, "neuroscience": {"bio": 0.7, "psycho": 0.273, "social": 0.027}, "developmental_psychology": {"bio": 0.513, "psycho": 0.312, "social": 0.175}, "genetics": {"bio": 0.887, "psycho": 0.04, "social": 0.073}, "epidemiology": {"bio": 0.55, "psycho": 0.2, "social": 0.25}}, "bps_by_era": {"Pre-2000": {"bio": 0.34, "psycho": 0.33, "social": 0.33}, "2000–2014": {"bio": 0.491, "psycho": 0.283, "social": 0.226}, "2015–Present": {"bio": 0.443, "psycho": 0.329, "social": 0.228}}, "evidence_pyramid": {"review_or_commentary": 164, "epidemiological_cohort": 43, "meta_analysis": 16, "systematic_review": 21, "neuroimaging": 6, "rct": 12, "qualitative": 15, "genetics_gwas": 2, "historical": 4, "philosophical_conceptual": 5}, "weird_analysis": {"weird_pct": 89.8, "non_weird_pct": 10.2, "unknown_geo_count": 13, "known_geo_count": 275, "by_region": {"Western & Northern Europe": 120, "North America": 74, "Oceania": 35, "East & Southeast Asia": 15, "Southern & Eastern Europe": 11, "Middle East & North Africa": 10, "Latin America": 7, "Sub-Saharan Africa": 3}, "top_countries": [{"country": "GB", "count": 50}, {"country": "CA", "count": 45}, {"country": "AU", "count": 35}, {"country": "US", "count": 29}, {"country": "NL", "count": 20}, {"country": "SE", "count": 19}, {"country": "FR", "count": 14}, {"country": "IT", "count": 9}, {"country": "CN", "count": 9}, {"country": "BE", "count": 9}]}, "epistemic_distribution": {"active_debate": 16, "mainstream_consensus": 28}, "validity_index": 76.8, "controversy_index": 53.2, "literature_comorbidity_updates": [{"target_id": "specific_learning_disorder", "target_name": "Specific Learning Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-A1DFF66892"], "description": "Usually associated with dyslexia, DCD or attention deficit disorder; no rate given"}, {"target_id": "adhd", "target_name": "Attention-Deficit/Hyperactivity Disorder", "odds_ratio": null, "co_occurrence_pct": null, "likelihood_score": 0.56, "supporting_paper_count": 1, "supporting_paper_ids": ["P-BAD222A1D8"], "description": "Cohort was selected for ADHD with and without DCD, so no co-occurrence rate can be inferred"}]}
```

## Source Paper Digest (Deep-Extracted + Cited Surveyed Works)
- [P-2B1F1456F3] (2022) Behavioral and Neuroimaging Research on Developmental Coordination Disorder (DCD): A Combined Systematic Review and Meta | disc=neuroscience | tier=active_debate | n=N/A | bps=(0.75/0.22/0.03) | findings: One hundred DCD-control comparison papers (1,374 effect sizes) showed the most profound deficits in areas including voluntary gaze control during movement, cognitive-motor integration and internal modeling.; The neurocognitive basis of DCD remains an issue of continued debate. | quotes: "The neurocognitive basis of Developmental Coordination Disorder (DCD; or motor clumsiness) remains an issue of continued debate." (Ongoing debate)
- [P-9432F0AC3C] (2023) Translation and Adaptation of the Adult Developmental Coordination Disorder/Dyspraxia Checklist (ADC) into Asian Uzbekis | disc=clinical_psychology | tier=mainstream_consensus | n=301 | bps=(0.40/0.45/0.15) | findings: In 301 Uzbek adults, the translated Adult DCD/Dyspraxia Checklist showed a one-factor structure with moderate psychometric properties.; More studies are needed to confirm cut-off scores for the Uzbek version. | quotes: "In the Uzbek version, a one-factor structure was identified, and moderated psychometric properties were found" (Factor structure)
- [P-14E00247C7] (2010) The genetics of autism spectrum disorders and related neuropsychiatric disorders in childhood | disc=genetics | tier=mainstream_consensus | n=10895 | bps=(0.85/0.05/0.10) | findings: Genetic effects accounted for 70% (95% CI 35-83) of variation in liability for DCD in Swedish 9- and 12-year-old twins (N=10,895).; Substantial proportions of the genetic variance for autism spectrum disorders were shared with ADHD, DCD and tic disorder, prompting caution about diagnostic entities in gene-finding. | quotes: "Different neuropsychiatric disorders seem to have a common genetic etiology, suggesting caution in the use of diagnostic entities" (Caution about diagnostic entities)
- [P-BAD222A1D8] (2000) Natural outcome of ADHD with developmental coordination disorder at age 22 years: a controlled, longitudinal, community- | disc=epidemiology | tier=mainstream_consensus | n=101 | bps=(0.50/0.25/0.25) | findings: At age 22, 58% of the childhood ADHD/DCD group had a poor outcome compared with 13% of the comparison group.; The authors suggest screening in schools and clinics so that therapies can start early. | quotes: "In the ADHD/DCD group 58% had a poor outcome compared with 13% in the comparison group" (Adult outcome)
- [P-0DE0A6B52D] (2013) Understanding performance deficits in developmental coordination disorder: a meta-analysis of recent research | disc=neuroscience | tier=mainstream_consensus | n=6204 | bps=(0.65/0.33/0.02) | findings: Meta-analysis of 129 studies (2797 children with DCD, 3407 typically developing; 1785 effect sizes) found a moderate to large generalized performance deficit.; The results suggest that disrupted predictive control of action may be fundamental in DCD. | quotes: "The results suggest that the predictive control of action may be a fundamental disruption in DCD, along with the ability to develop stable coordination patterns." (Predictive control hypothesis)
- [P-36ABBDC5BD] (2017) Cognitive and neuroimaging findings in developmental coordination disorder: new insights from a systematic review of rec | disc=neuroscience | tier=mainstream_consensus | n=N/A | bps=(0.70/0.27/0.03) | findings: Across 106 studies, behavioural data showed deficits in anticipatory control of movement, basic processes of motor learning and cognitive control, often moderated by task type and difficulty.; Fifteen neuroimaging studies reported reduced right medial orbitofrontal cortical thickness and altered activation across prefrontal, parietal and cerebellar networks. | quotes: "Importantly, however, performance issues in DCD were often shown to be moderated by task type and difficulty." (Task moderation)
- [P-23946AECC6] (2018) Evaluating the evidence for motor-based interventions in developmental coordination disorder: A systematic review and me | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.60/0.35/0.05) | findings: Across motor-based intervention studies the overall effect was large (Cohen's d 1.06) but the range was wide; 19 studies gave standardized motor outcomes.; The authors urge caution because of varied methodological quality and large confidence intervals in some studies. | quotes: "given the varied methodological quality and the large confidence intervals of some studies, the results should be interpreted with caution." (Caution on pooled effect)
- [P-A533F37BB1] (2021) Attentional and executive functions in children and adolescents with developmental coordination disorder and the influen | disc=cognitive_psychology | tier=mainstream_consensus | n=N/A | bps=(0.45/0.50/0.05) | findings: A review of 41 studies reports weaknesses in inhibitory control, working memory, planning, nonverbal fluency and general executive functioning in children with DCD.; Comorbid disorders seemingly contribute to the verbal working memory findings. | quotes: "The presence of comorbid disorders seemingly contributes to the verbal working memory difficulties findings." (Comorbidity influence)
- [P-16CA829EAB] (2009) Centrotemporal sharp wave EEG trait in rolandic epilepsy maps to Elongator Protein Complex 4 (ELP4) | disc=genetics | tier=mainstream_consensus | n=N/A | bps=(0.96/0.02/0.02) | findings: Centrotemporal sharp waves in rolandic epilepsy were linked to 11p13 (HLOD 4.30) and fine-mapped to ELP4 variants; the trait is described as frequently observed in developmental disorders including DCD.; The ELP4 finding concerns the rolandic epilepsy EEG trait, with a hypothesised non-coding mutation affecting neurodevelopment; it is not a test of DCD. | quotes: "Here we report the first genome-wide linkage scan in RE for the EEG trait, centrotemporal sharp waves (CTS), with genome-wide linkage of CTS to 11p13 (HLOD 4.30)." (Linkage result for epilepsy trait)
- [P-FBFF9B56AE] (2015) Developmental coordination disorder: core sensori-motor deficits, neurobiology and etiology | disc=cognitive_psychology | tier=active_debate | n=N/A | bps=(0.75/0.20/0.05) | findings: High-level sensorimotor deficits in DCD are probably multifactorial, involving predictive coding deficits and weaknesses in perceptual and sensory integration.; Environmental risk factors probably interplay with genetic factors that have not been sufficiently identified. | quotes: "DCD has several environmental risk factors which probably interplay with genetic factors but those have not been sufficiently identified." (Unresolved etiology)
- [P-958AB6634D] (2018) Developmental Coordination Disorder and Its Association With Developmental Comorbidities at 6.5 Years in Apparently Heal | disc=epidemiology | tier=mainstream_consensus | n=573 | bps=(0.80/0.10/0.10) | findings: DCD was present in 37.1% (85/229) of extremely preterm children without neurodevelopmental disabilities versus 5.5% (19/344) of term-born controls (adjusted OR 7.92; 99% CI 3.69-17.20).; Preterm children with DCD had increased risk of behavioural, attentional and executive problems compared with term-born peers. | quotes: "Developmental coordination disorder was present in 85 of 229 (37.1%) preterm children and in 19 of 344 controls (5.5%)" (Prevalence by gestation)
- [P-3A18716C65] (2013) Quality of life domains affected in children with developmental coordination disorder: a systematic review | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.35/0.35/0.30) | findings: Of 41 included articles, only one used a quality-of-life measure as an outcome, so quality of life in children with DCD remains largely unknown.; Most studies reported significantly poorer physical, psychological and social functioning in children with DCD than in peers. | quotes: "Despite the impact of DCD on multiple domains, only one study used a QOL measure as an outcome." (Measurement gap) | "Most studies reported significantly poorer results in physical, psychological and social functioning in children with DCD compared with peers." (Multi-domain impact)
- [P-55DDD2022C] (2018) Motor Skill Interventions in Children With Developmental Coordination Disorder: A Systematic Review and Meta-Analysis | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.50/0.40/0.10) | findings: Motor skill interventions showed a moderate immediate effect on motor performance (Hedges g = .63; 95% CI .31-.94); 66 studies were included, 18 of them eligible for meta-analysis.; Short-term effects were more robust with a large training dose and a high-frequency practice schedule. | quotes: "These effects are more robust in interventions using a large training dose and a practicing schedule of high frequency." (Dose moderation)
- [P-FAF18FF9B2] (2001) A pilot trial of a cognitive treatment for children with developmental coordination disorder | disc=clinical_psychology | tier=active_debate | n=20 | bps=(0.20/0.65/0.15) | findings: In a pilot trial of 20 children, both treatments improved self-rated performance and satisfaction, with greater gains for CO-OP than for the contemporary treatment approach.; The authors state that replication is needed because there was no control group and the groups differed before treatment. | quotes: "This outcome still needs replication as no control group was involved and because of the occurrence of pre-treatment differences between the CO-OP and CTA groups on relevant measur" (Limits of the pilot)
- [P-2FDCDCE5BD] (2020) Symptoms of anxiety and depression in children with developmental coordination disorder: a systematic review | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.35/0.40/0.25) | findings: All six included studies found more anxiety and depression symptoms in children with DCD than in typically developing peers, with medium effect sizes.; Of 581 studies identified, six were included, all rated moderate to high quality. | quotes: "Children with developmental coordination disorder are at higher risk of developing symptoms of anxiety and depression than their typically developing peers." (Internalizing risk)
- [P-30BAFC5741] (2009) Prevalence of developmental coordination disorder using the DSM-IV at 7 years of age: a UK population-based study | disc=epidemiology | tier=mainstream_consensus | n=6990 | bps=(0.40/0.25/0.35) | findings: Applying DSM-IV criteria to 6990 UK children with complete data gave a prevalence of 1.7% (119 children) at a mean age of 7.5 years; a further 222 had probable DCD under broader cut-offs.; This prevalence is lower than in studies that did not account for the impact of poor coordination on daily living.; DCD risk was increased in families from lower socioeconomic backgrounds. | quotes: "One hundred nineteen children met criteria for developmental coordination disorder, resulting in a prevalence of 17 of 1000 children at a mean age of 7.5 years (SD: 2.9 months)." (Strict-criteria prevalence)
- [P-35C4276D32] (2003) Developmental coordination impairments in adulthood | disc=cognitive_psychology | tier=mainstream_consensus | n=19 | bps=(0.60/0.35/0.05) | findings: Nineteen adults with diagnosed or self-reported DCD, compared with matched controls, performed more poorly as a group across all motor tasks.; Retained motor difficulties can exclude adults from important activities of daily living, and task measures classified drivers versus non-drivers. | quotes: "Adults do retain motor difficulties and these can exclude them from important activities of daily living." (Adult persistence)
- [P-9ACA0F51E7] (2019) Mental Disorder (Illness) (Stanford Encyclopedia of Philosophy) | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.34/0.33/0.33) | findings: Terms for mental disorder and particular diagnostic labels are contested, and some question whether these mental differences are illnesses or disorders at all.; DSM and ICD revisions of titles and terminology have often aimed solely at reducing negative and stigmatizing associations. | quotes: "Controversy attaches to these terms, as it does to particular" (Contested terminology (general, not DCD-specific))
- [P-ECDB382404] (2024) The prevalence of developmental coordination disorder in children: a systematic review and meta-analysis | disc=epidemiology | tier=mainstream_consensus | n=31203 | bps=(0.50/0.20/0.30) | findings: Pooling 18 papers (31,203 participants) gave a DCD prevalence of 5%: 7% (95% CI 4%-10%) in boys and 4% (95% CI 3%-7%) in girls.; Subgroup prevalence was 4% in Asia, 2% in Europe and 6% in North America. | quotes: "The prevalence of children with DCD was found to be 5%." (Pooled prevalence)
- [P-E0B3A3AE26] (2021) Children and young people's experiences of living with developmental coordination disorder/dyspraxia: A systematic revie | disc=anthropology | tier=active_debate | n=N/A | bps=(0.10/0.35/0.55) | findings: A meta-ethnography of 15 studies found that children describe a mismatch between their abilities and performance norms, leading to negative self-appraisal, bullying and exclusion.; Service provision should address social and attitudinal environments, friendship, inclusion and stigma-based bullying, particularly in school. | quotes: "The social and attitudinal environmental context of children and young people with DCD profoundly influences their experiences." (Social context)
- [P-66D8DF00EB] (2025) Motor-Based Interventions in Children with Developmental Coordination Disorder: A Systematic Review and Meta-analysis of | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.55/0.35/0.10) | findings: Across 32 randomised trials, motor-based interventions improved overall motor skills (g = 1.00; 95% CI 0.48 to 1.52).; No improvement was observed in participation, and effects on psychosocial outcomes were not statistically significant.; Effects of process-oriented strategies on motor skills and activity performance remain inconclusive because few studies were included. | quotes: "no improvements were observed in children's participation levels, and no statistically significant effects were observed on psychosocial outcomes." (Limited transfer)
- [P-A1DFF66892] (2018) Automated human-level diagnosis of dysgraphia using a consumer tablet | disc=clinical_psychology | tier=mainstream_consensus | n=298 | bps=(0.50/0.40/0.10) | findings: Dysgraphia is described as usually associated with dyslexia, DCD (dyspraxia) or attention deficit disorder.; In data from 298 children, 56 with dysgraphia, a tablet-based Random Forest classifier achieved 96.6% sensitivity and 99.2% specificity for dysgraphia, not DCD. | quotes: "Our method achieved 96.6% sensibility and 99.2% specificity." (Classifier accuracy for dysgraphia, not DCD)
- [P-B57EBF6107] (2019) Do video game interventions improve motor outcomes in children with developmental coordination disorder? A systematic re | disc=developmental_psychology | tier=active_debate | n=N/A | bps=(0.55/0.35/0.10) | findings: Fifteen articles, including eight randomised trials, gave mixed and conflicting evidence on video game interventions for motor outcomes.; Evidence of effectiveness was limited by low sample sizes and low to moderate methodological quality. | quotes: "Mixed effects of video game intervention on outcome were found, with conflicting evidence across studies." (Conflicting results)
- [P-E5AADDA953] (2002) Stigma and its management: a pilot study of parental perceptions of the experiences of children with developmental coord | disc=sociology | tier=active_debate | n=8 | bps=(0.15/0.25/0.60) | findings: In a pilot interview study, 8 parents of 6 children with DCD believed that their children's impairments restrict participation in society.; Interactions between impairment and participation are interpreted in terms of stigma and its management. | quotes: "The analysis revealed that the parents believed that their children's impairments restrict their participation in society." (Parent-reported participation restriction)
- [P-525C9584B5] (2024) A transdiagnostic approach to neurodiversity in a representative population sample: The N+ 4 model | disc=clinical_psychology | tier=active_debate | n=995 | bps=(0.40/0.45/0.15) | findings: In a representative UK sample of 995 adults, neurodiversity traits, including DCD/dyspraxia traits, were best explained by a bifactor model with one general N factor and four condition-specific factors.; The neurodiversity concept is presented as drawing on research, practice and lived experience to suggest new ways of thinking about neurodevelopmental conditions. | quotes: "neurodiversity characteristics were best explained using a bifactor model with one general "N" factor and four condition-specific factors." (Bifactor structure)
- [P-6701E400C8] (2024) Awareness about developmental coordination disorder | disc=public_health | tier=mainstream_consensus | n=N/A | bps=(0.35/0.25/0.40) | findings: Despite a stated prevalence of 5-6%, little is known about DCD among professionals in child healthcare and education.; Parents have expressed frustration about the lack of awareness of DCD. | quotes: "It is therefore surprising that so little is known about it among professionals in child healthcare and education." (Awareness gap)
- [P-7F7790A63C] (2021) The experiences of foundation doctors with dyspraxia: a phenomenological study | disc=phenomenology | tier=active_debate | n=3 | bps=(0.15/0.45/0.40) | findings: Three UK foundation doctors with dyspraxia saw it as a positive part of their identity, adopting a 'difference view'.; Participants felt further education about dyspraxia is needed to change perceived stigma; doctors often mask difficulties through coping strategies. | quotes: "Doctors with dyspraxia often mask their difficulties through sophisticated coping strategies." (Masking) | "believe that their dyspraxia was a positive aspect of their identity, adopting a "difference view"." (Difference view)
- [P-868175B4C7] (2011) Rationale, design and methods for a randomised and controlled trial of the impact of virtual reality games on motor comp | disc=public_health | tier=mainstream_consensus | n=N/A | bps=(0.50/0.30/0.20) | findings: This protocol describes a crossover randomised trial planning to recruit 30 children aged 10-12 with poor coordination to test active electronic games over 16-week conditions; no results are reported.; The rationale links impaired motor development to greater risk of obesity, musculoskeletal disorders, low social confidence and poor mental health. | quotes: "Thirty children aged 10-12 years with poor motor coordination (≤ 15th percentile) will be recruited and randomised" (Planned, not achieved, sample)
- [P-7DFF9A642D] (2024) "It feels as though I need to exert more effort than others": the experience of daily participation of young adults with | disc=phenomenology | tier=active_debate | n=10 | bps=(0.15/0.45/0.40) | findings: Ten young adults with DCD described some activities as giving pleasure while others required constant effort and caused stress and shame.; Participants perceived their social environment both as a source of criticism and as a source of support. | quotes: "reveals the participants' dual perception of their environment - as a source of criticism as well as a source of support." (Dual role of social environment)
- [P-6F6B40F68F] (2006) Mysteries and mazes: parents' experiences of children with developmental coordination disorder | disc=phenomenology | tier=active_debate | n=13 | bps=(0.15/0.35/0.50) | findings: In-depth interviews with 13 parents produced three themes: unravelling the mystery, negotiating the maze and parenting dilemmas.; The authors stress occupational performance issues, facilitating parents' understanding, and early intervention. | quotes: "the perspective of parents is often overlooked both in research and in practice." (Neglected parent perspective)
- [P-DAF4B34839] (2020) Cognitive and motor function in developmental coordination disorder | disc=developmental_psychology | tier=mainstream_consensus | n=186 | bps=(0.50/0.45/0.05) | findings: Around half of children initially diagnosed with DCD had the same diagnosis at 2-year follow-up.; In 186 children, 52 with DCD, 41% of the DCD group had executive function deficits, and children with persisting DCD had lower executive function than typically developing children at both time points. | quotes: "Around half of children initially diagnosed with developmental coordination disorder (DCD) had the same diagnosis at 2-year follow-up." (Diagnostic persistence)
- [P-587DC76DD6] (2021) Genome-Wide Association Study of Motor Coordination | disc=genetics | tier=mainstream_consensus | n=4542 | bps=(0.85/0.05/0.10) | findings: The first GWAS of motor coordination (N = 4542) found no SNP at genome-wide significance; 59 SNPs showed suggestive associations.; Five preliminary candidate genes, including IQSEC1, were identified, and the authors state that further validation is essential. | quotes: "No single nucleotide polymorphisms (SNPs) met the threshold for genome-wide significance, however, 59 SNPs showed suggestive associations." (Null at genome-wide threshold)
- [P-BD5CE36208] (2021) Awareness and knowledge of developmental coordination disorder: A survey of caregivers, teachers, allied health professi | disc=public_health | tier=mainstream_consensus | n=494 | bps=(0.20/0.35/0.45) | findings: In a survey of 494 Australians, about half knew the term DCD and every stakeholder group was more familiar with dyspraxia.; Fewer than 20% of the allied health and medical professionals who had identified or diagnosed DCD felt DSM-5 contained adequate information for diagnosis.; Only 16% of primary caregivers were confident that a physician would provide an accurate and timely diagnosis. | quotes: "DCD and related terms were among the least known childhood disorders." (Low awareness) | "Every stakeholder group showed poor recognition of the social and psychological effects of DCD." (Psychosocial effects overlooked)
- [P-CAEAED9C85] (2013) Efficacy of interventions to improve motor performance in children with developmental coordination disorder: a combined  | disc=clinical_psychology | tier=mainstream_consensus | n=N/A | bps=(0.60/0.35/0.05) | findings: Pooled effects were strong for task-oriented intervention (dw = 0.89) and physical/occupational therapies (dw = 0.83) and weak for process-oriented intervention (dw = 0.12).; Process-oriented approaches are not recommended for improving motor performance in DCD.; Methylphenidate was studied in three studies (dw = 0.79), but evidence on chemical supplements is judged insufficient for a recommendation. | quotes: "Process-oriented approaches are not recommended for improving motor performance in DCD, whereas the evidence for chemical supplements for children with DCD is currently insufficien" (Treatment recommendation)
- [P-09946C900C] (2021) Balance control in individuals with developmental coordination disorder: A systematic review and meta-analysis | disc=psychiatry | tier=mainstream_consensus | n=2255 | bps=(0.85/0.13/0.02) | findings: Children with DCD scored significantly worse than typically developing peers on the Movement ABC balance subscale (mean SMD 1.63; 95% CI 1.30 to 1.97).; The review covers 31 studies (1152 individuals with DCD, 1103 typically developing peers), of which 17 were meta-analysed; the authors call for longitudinal designs. | quotes: "Children with DCD perform poorer on different domains of balance compared to TD peers." (Balance deficits)
- [P-86E70E5A55] (2023) Relationships between motor skills and executive functions in developmental coordination disorder (DCD): A systematic re | disc=cognitive_psychology | tier=active_debate | n=N/A | bps=(0.45/0.50/0.05) | findings: Of 30,808 articles screened, eleven met criteria; nine studies showed weak to strong correlations between aspects of motor skills and executive functions.; The authors conclude that limited evidence supports the relationship between motor skills and executive functions in DCD. | quotes: "Limited evidence supports the relationships between motor skills and EFs among individuals with DCD." (Limited evidence)
- [P-DED390B36F] (2011) Developmental coordination disorder in school-aged children born very preterm and/or at very low birth weight: a systema | disc=developmental_psychology | tier=mainstream_consensus | n=N/A | bps=(0.80/0.05/0.15) | findings: Across 16 articles, DCD was more prevalent in very preterm and/or very low birth weight children than in full-term or normal birth weight controls.; Mechanisms underlying DCD in the preterm population remain to be determined. | quotes: "research should focus on determining the mechanisms underlying DCD in the preterm population." (Unknown mechanism)
- [P-DD6826B917] (2007) A trajectory of troubles: parents' impressions of the impact of developmental coordination disorder | disc=developmental_psychology | tier=active_debate | n=13 | bps=(0.20/0.40/0.40) | findings: Parents of 13 children described a progression from motor and play concerns to self-care, academic and peer problems and then to self-esteem and emotional health challenges.; The impact of DCD should be understood in relation to developmental age and environmental expectations. | quotes: "Defining the developmental trajectory of children with DCD highlights the importance of understanding the impact of this disorder as it relates to developmental age and environment" (Developmental framing)
- [P-A35FC49F7E] (2023) The Lived Experience of Adults with Dyspraxia/DCD | disc=sociology | tier=active_debate | n=49 | bps=(0.10/0.25/0.65) | findings: Interviews with 23 people with dyspraxia and 26 medical and education professionals set lived experience against dominant biomedical conceptions.; The thesis examines how institutions shape the identity of people with dyspraxia. | quotes: "Sets lived experience against dominant biomedical conceptions and examines how institutions shape identity." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-384E52A012] (2026) ‘The world is just so fast, and I’m not fast… it’s just really, really difficult to keep up’: A qualitative exploration  | disc=lived_experience | tier=active_debate | n=10 | bps=(0.10/0.35/0.55) | findings: Ten adults with DCD discussed care, education, employment and relationships and often felt isolated and misunderstood.; The authors call for a lifespan approach. | quotes: "They often felt isolated and misunderstood, and the authors call for a lifespan approach." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-7C30615EAA] (1995) Developmental Dyspraxia by Any Other Name: Are They All Just Clumsy Children? | disc=philosophy_of_psychiatry | tier=active_debate | n=N/A | bps=(0.34/0.33/0.33) | findings: The paper asks whether DCD, clumsiness, developmental dyspraxia and sensory integrative dysfunction are equivalent.; Confusion across fields is attributed to the introduction of the DCD category. | quotes: "Attributes confusion across fields to the introduction of the DCD category." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-DE0AA6E355] (2007) Children with developmental coordination disorders | disc=psychiatry | tier=mainstream_consensus | n=N/A | bps=(0.45/0.30/0.25) | findings: DCD is presented as a long-recognised condition under a newer name.; The review outlines variation in the terms used for the condition and its effects on academic work and daily living.
- [P-DB7DCF2FA6] (2012) Awareness and knowledge of developmental co-ordination disorder among physicians, teachers and parents | disc=public_health | abstract: Among 1,297 parents, teachers and physicians, knowledge of the social, emotional and physical effects was limited. Describes diagnosis as a long and frustrating path for families.
- [P-90B089F56E] (2025) Children Suspected for Developmental Coordination Disorder in Hong Kong | disc=anthropology | tier=mainstream_consensus | n=656 | bps=(0.35/0.35/0.30) | findings: Parents of 656 children aged 5 to 12 across Hong Kong were surveyed with the DCDQ, adding East Asian evidence on motor, health, affective and cognitive outcomes. | quotes: "Surveyed parents of 656 children aged 5 to 12 across Hong Kong using the DCDQ." (SCOUT-WRITTEN SUMMARY, NOT THE AUTHORS' OWN WORDING (do not display as a quotation from th)
- [P-4D509656E9] (2026) Bridging the Awareness Gap and Resource Needs Related to Developmental Coordination Disorder: Perspectives of Teachers a | disc=public_health | tier=mainstream_consensus | n=N/A | bps=(0.10/0.30/0.60) | findings: A cross-sectional online survey of teachers and parents identified teacher factors associated with DCD knowledge and with support needs.

## Executive Hub Draft To Audit
### Overview
Developmental coordination disorder (DCD) has a well-replicated behavioural signature and an unsettled explanation. A meta-analysis of 129 studies found a moderate to large generalized performance deficit and proposed disrupted predictive control of action as a possible core [P-0DE0A6B52D]; a later synthesis of 100 papers still describes the neurocognitive basis as a matter of continued debate [P-2B1F1456F3]. This hub surveys 288 papers, of which 44 were deep-extracted. The corpus-derived Validity Index is 76.8 and the Controversy Index 53.2; both describe this literature, not the biological truth of the category.

Group differences do not settle where the boundary lies. Around half of children initially diagnosed with DCD kept the diagnosis at two-year follow-up in one cohort [P-DAF4B34839]. A UK study applying DSM-IV criteria, including impact on daily living, found a prevalence of 1.7% [P-30BAFC5741], whereas a meta-analysis pooled 5% [P-ECDB382404]. Swedish twin data attributed 70% (95% CI 35-83) of variation in DCD liability to genetic effects but also found genetic overlap with autism, prompting caution about diagnostic entities [P-14E00247C7]. The first genome-wide study of motor coordination (N = 4542) found no genome-wide significant variant [P-587DC76DD6]. That null does not show that common variants are unimportant.

Across the 44 deep-extracted papers, framing averages 45.7% biological, 31.3% psychological and 23.0% social. The split depends on who is asking: the 11 biological-approach papers average 68.7% biological content, and the 6 philosophical-approach papers average 20.5%. Risk evidence itself crosses these lines, since DCD is more common after extremely preterm birth [P-958AB6634D] and in families of lower socioeconomic background [P-30BAFC5741]. Discipline-level citation cohesion is 74.3 and approach-level cohesion 50.3. No history of psychiatry, bioethics or law, or critical psychiatry paper was surveyed, and the single psychopharmacology paper was not deep-extracted. Among 275 papers with known geography, 89.8% come from WEIRD settings, although studies from Hong Kong [P-90B089F56E] and Uzbekistan [P-9432F0AC3C] begin to widen the base.

The mainstream view, a neurodevelopmental motor disorder treatable with motor-based practice, has real support: 32 randomised trials gave a pooled gain in motor skills (g = 1.00; 95% CI 0.48 to 1.52), but no improvement in participation [P-66D8DF00EB]. That gap is where qualitative work presses hardest. Children describe a mismatch between their abilities and performance norms [P-E0B3A3AE26], and young adults describe activities that demand constant effort and bring stress and shame [P-7DFF9A642D]. Three UK doctors with dyspraxia went further, treating it as a positive part of identity [P-7F7790A63C]. This "difference view" rests on very small samples, but it asks a question the motor trials do not: whether better movement scores are the outcome that matters most.

### 11 Key Takeaways
- **validity_state_of_research** (State of Research & Construct Validity): The group-level motor deficit is well replicated: 129 studies showed a moderate to large generalized performance deficit [P-0DE0A6B52D], and balance scores were significantly worse than in typically developing peers (mean SMD 1.63; 95% CI 1.30 to 1.97) [P-09946C900C]. Mechanism is less secure, because deficits were often moderated by task type and difficulty [P-36ABBDC5BD] and the neurocognitive basis remains debated [P-2B1F1456F3]. The Validity Index of 76.8 is a corpus-derived indicator, not a measure of biological truth. ['P-0DE0A6B52D', 'P-09946C900C', 'P-36ABBDC5BD', 'P-2B1F1456F3']
- **controversy_fault_lines** (Controversy & Epistemic Fault Lines): One dispute is about the label: a 1995 paper asked whether DCD, clumsiness, developmental dyspraxia and sensory integrative dysfunction are equivalent [P-7C30615EAA], and Australian respondents in 2021 were still more familiar with 'dyspraxia' than with DCD [P-BD5CE36208]. A second concerns whether process-oriented therapy works, with one review recommending against it for motor performance [P-CAEAED9C85] and a later one calling the evidence inconclusive because few studies were included [P-66D8DF00EB]. The corpus-derived Controversy Index is 53.2. ['P-7C30615EAA', 'P-BD5CE36208', 'P-CAEAED9C85', 'P-66D8DF00EB']
- **biopsychosocial_balance** (Biopsychosocial Balance): Over the 44 deep-extracted papers, content averages 45.7% biological, 31.3% psychological and 23.0% social; this describes how the papers frame DCD, not what causes it. Twin data support substantial heritability [P-14E00247C7], and extremely preterm birth carries a markedly higher rate (37.1% versus 5.5% in term-born controls) [P-958AB6634D], while lower socioeconomic background also raises risk [P-30BAFC5741]. A review holds that environmental risks probably interplay with genetic factors that are not yet sufficiently identified [P-FBFF9B56AE]. ['P-14E00247C7', 'P-958AB6634D', 'P-30BAFC5741', 'P-FBFF9B56AE']
- **historical_trajectory** (Historical Trajectory & Paradigm Shifts): A 2007 review presents DCD as a long-recognised condition under a newer name [P-DE0AA6E355]. No history-of-psychiatry paper was surveyed, and only 1 deep-extracted paper predates 2000, so this corpus cannot support a claim about how biological or social framing has shifted. On individual trajectories, a small study found that adults with DCD still performed worse than matched controls across all motor tasks [P-35C4276D32], although about half of diagnosed children in another cohort no longer had the same diagnosis after two years [P-DAF4B34839]. ['P-DE0AA6E355', 'P-35C4276D32', 'P-DAF4B34839']
- **interdisciplinary_interfaces** (Interdisciplinary Interfaces): DCD meets mental health at a consistent point: all six studies in one review found more anxiety and depression symptoms than in typically developing peers [P-2FDCDCE5BD]. Its interface with schools and clinics is weaker, since little is known about it among child healthcare and education professionals [P-6701E400C8]. Discipline-level citation cohesion is 74.3, but approach-level cohesion is 50.3, which suggests that ties between the broad approaches are looser than ties between individual disciplines. ['P-2FDCDCE5BD', 'P-6701E400C8']
- **mainstream_vs_fringe** (Mainstream vs. Heterodox vs. Fringe Theories): Of the 44 deep-extracted papers, 28 were coded as mainstream consensus and 16 as active debate; none was coded as fringe. The main alternatives are a transdiagnostic account in which neurodivergent traits share one general factor plus condition-specific factors [P-525C9584B5] and a 'difference view' of dyspraxia as a positive aspect of identity [P-7F7790A63C]. Neither disputes that motor difficulty exists, so neither should be grouped with discredited ideas. ['P-525C9584B5', 'P-7F7790A63C']
- **nosology_heterogeneity** (Nosology & Diagnostic Heterogeneity): Diagnostic boundaries move with criteria and time: prevalence was 1.7% when DSM-IV criteria including daily-life impact were applied [P-30BAFC5741], and about half of initial diagnoses persisted at two years [P-DAF4B34839]. Genetic variance for autism spectrum disorders was partly shared with DCD, ADHD and tic disorder [P-14E00247C7]. Comorbid disorders also seem to contribute to verbal working memory findings attributed to DCD [P-A533F37BB1]. ['P-30BAFC5741', 'P-DAF4B34839', 'P-14E00247C7', 'P-A533F37BB1']
- **evidence_quality_replication** (Evidence Quality & Replication Health): The corpus is broad but shallowly read: 6.9% of the 288 surveyed papers are held in full text, and only 4 of the 44 deep extractions used full text. Reviewers advise caution about pooled motor effects because of varied methodological quality and large confidence intervals in some studies [P-23946AECC6]. The motor-coordination GWAS (N = 4542) had no genome-wide significant result and its candidate genes need validation [P-587DC76DD6], so it neither identifies nor excludes a common-variant contribution. ['P-23946AECC6', 'P-587DC76DD6']
- **treatment_landscape** (Treatment & Intervention Landscape): Motor-based interventions improve motor skills, with pooled estimates ranging from moderate (g = .63; 95% CI .31-.94) [P-55DDD2022C] to large (g = 1.00; 95% CI 0.48 to 1.52) [P-66D8DF00EB]. The latter review found no improvement in participation and no statistically significant psychosocial effect [P-66D8DF00EB], which is not proof that such benefits are impossible. Evidence on video games is mixed [P-B57EBF6107], and methylphenidate was examined in only three studies in one review, which judged evidence on chemical supplements insufficient for a recommendation [P-CAEAED9C85]. ['P-55DDD2022C', 'P-66D8DF00EB', 'P-B57EBF6107', 'P-CAEAED9C85']
- **cross_cultural_demographic** (Cross-Cultural & Demographic Variance): A meta-analysis pooled prevalence at 5%, with 7% in boys (95% CI 4%-10%) and 4% in girls (95% CI 3%-7%), and subgroup figures of 4% in Asia, 2% in Europe and 6% in North America [P-ECDB382404]; overlapping sex intervals and differing methods argue against a cultural or biological reading of these gaps. Of 275 surveyed papers with known geography, 89.8% are WEIRD and only 3 come from Sub-Saharan Africa. An Uzbek adaptation of an adult checklist still needs confirmed cut-off scores [P-9432F0AC3C]. ['P-ECDB382404', 'P-9432F0AC3C']
- **lived_experience_epistemic** (Lived-Experience & Epistemic Perspectives): Ten young adults described the social environment as both a source of criticism and a source of support [P-7DFF9A642D], and a synthesis of 15 studies with children linked negative self-appraisal to a mismatch with performance norms [P-E0B3A3AE26]. Caregivers also doubt clinical recognition: only 16% were confident that a physician would diagnose accurately and in time [P-BD5CE36208]. The parent perspective has been described as often overlooked in research and practice [P-6F6B40F68F], and these qualitative samples are small. ['P-7DFF9A642D', 'P-E0B3A3AE26', 'P-BD5CE36208', 'P-6F6B40F68F']

### Discipline Perspectives
- **psychiatry**: Psychiatry treats DCD as a neurodevelopmental disorder defined by impaired motor skill with functional consequences, and studies its co-occurring anxiety and depression symptoms [P-2FDCDCE5BD]. The 78 surveyed papers include 5 deep-extracted ones, averaging 56.0% biological, 30.6% psychological and 13.4% social content. | Methods: Systematic reviews and meta-analyses of clinical samples, standardized motor tests and intervention trials [P-66D8DF00EB] [P-09946C900C]. | Blind spots: Pooled motor scores can look like recovery while participation is unchanged [P-66D8DF00EB]. A category-first approach also tends to hide how far the environment sets the threshold for impairment.
- **neuroscience**: Neuroscience frames DCD as a disturbance of anticipatory or predictive control, motor learning and cognitive control [P-36ABBDC5BD]. The 67 surveyed papers include 3 deep-extracted ones, averaging 70.0% biological, 27.3% psychological and 2.7% social content. | Methods: Case-control performance tasks and neuroimaging, combined through systematic review and meta-analysis [P-0DE0A6B52D] [P-2B1F1456F3]. | Blind spots: Only fifteen neuroimaging studies appeared in one review of 106 [P-36ABBDC5BD]. Group-average brain differences do not say whether a given child is impaired in daily life, and social context is almost absent from this framing.
- **genetics**: Genetics places DCD within a shared neurodevelopmental liability, with 70% (95% CI 35-83) of liability variation attributed to genetic effects in Swedish twins [P-14E00247C7]. The 6 surveyed papers include 3 deep-extracted ones, averaging 88.7% biological content, and one of those concerns an EEG trait in rolandic epilepsy, not DCD [P-16CA829EAB]. | Methods: Twin modelling, linkage analysis and genome-wide association [P-587DC76DD6]. | Blind spots: Heritability describes variation in a studied population and does not name mechanisms or rule out environmental effects. The available GWAS measured motor coordination, not diagnosed DCD, and was modest in size [P-587DC76DD6].
- **clinical_psychology**: Clinical psychology focuses on what can be changed, especially task-oriented and cognitive strategies for learning everyday skills [P-CAEAED9C85] [P-FAF18FF9B2]. The 17 surveyed papers include 7 deep-extracted ones, averaging 42.1% biological, 43.6% psychological and 14.3% social content. | Methods: Intervention trials, meta-analyses and questionnaire validation [P-55DDD2022C] [P-9432F0AC3C]. | Blind spots: Quality of life was measured as an outcome in only one of 41 reviewed articles [P-3A18716C65], so the field knows more about skill than about whether life improves.
- **cognitive_psychology**: Cognitive psychology asks whether executive functions form part of DCD, and one review of 41 studies reports weaknesses in inhibitory control, working memory and planning [P-A533F37BB1]. The 17 surveyed papers include 4 deep-extracted ones, averaging 56.2% biological, 38.8% psychological and 5.0% social content. | Methods: Laboratory tasks, matched controls and systematic review [P-35C4276D32] [P-86E70E5A55]. | Blind spots: Laboratory scores may absorb the effects of comorbid conditions [P-A533F37BB1], and evidence linking motor skill to executive function in DCD is limited [P-86E70E5A55].
- **developmental_psychology**: Developmental psychology reads DCD as a pathway in which early motor and play concerns can give way to academic, peer and self-esteem problems [P-DD6826B917]. The 34 surveyed papers include 4 deep-extracted ones, averaging 51.3% biological, 31.2% psychological and 17.5% social content. | Methods: Follow-up of diagnosed children, parent interviews and reviews of preterm cohorts [P-DAF4B34839] [P-DED390B36F]. | Blind spots: Two-year follow-up [P-DAF4B34839] cannot describe adult life, and parents' retrospective accounts may differ from what children themselves would report.
- **epidemiology**: Epidemiology treats DCD as a countable condition whose rate depends on criteria and population, from 1.7% under strict UK criteria [P-30BAFC5741] to a pooled 5% [P-ECDB382404]. The 49 surveyed papers include 4 deep-extracted ones, averaging 55.0% biological, 20.0% psychological and 25.0% social content. | Methods: Population cohorts, controlled follow-up and prevalence meta-analysis [P-958AB6634D] [P-BAD222A1D8]. | Blind spots: Counting cases assumes the threshold is already settled. Poor adult outcomes in a combined ADHD/DCD group (58% versus 13%) [P-BAD222A1D8] cannot be assigned to DCD alone.
- **public_health**: Public health frames DCD as a recognition and service problem: about half of 494 surveyed Australians knew the term [P-BD5CE36208]. The 5 surveyed papers include 4 deep-extracted ones, averaging 28.8% biological, 30.0% psychological and 41.2% social content. | Methods: Awareness surveys of families, teachers and clinicians, plus trial protocols [P-4D509656E9] [P-868175B4C7]. | Blind spots: Awareness campaigns tend to assume that more diagnosis is beneficial, and do not test whether labelling helps the child. Surveys may also over-represent people already interested in the condition.
- **sociology**: Sociology locates much of the difficulty in stigma and institutions, as when parents saw impairments restricting children's participation in society [P-E5AADDA953]. Both surveyed papers were deep-extracted (n = 2), averaging 12.5% biological, 25.0% psychological and 62.5% social content. | Methods: Small interview studies with families, adults with dyspraxia and professionals [P-E5AADDA953] [P-A35FC49F7E]. | Blind spots: Interviews cannot show how common stigma is or how much of the impairment it explains. With two studies, one of them a doctoral thesis, coverage is sparse.
- **phenomenology**: Phenomenological work describes DCD from within, as effort, stress, shame and also pleasure in daily activity [P-7DFF9A642D]. All 3 surveyed papers were deep-extracted, averaging 15.0% biological, 41.7% psychological and 43.3% social content. | Methods: In-depth interviews with small samples of parents, young adults and doctors [P-6F6B40F68F] [P-7F7790A63C]. | Blind spots: Samples of 3 to 13 people give depth, not prevalence. Articulate adults and professionals may not speak for people with greater impairment or less access to diagnosis.
- **philosophy_of_psychiatry**: Philosophy of psychiatry asks what the label picks out, including whether DCD, clumsiness and dyspraxia are the same thing [P-7C30615EAA], and whether mental differences should count as disorders at all [P-9ACA0F51E7]. The 4 surveyed papers include 2 deep-extracted ones, averaging 34.0% biological, 33.0% psychological and 33.0% social content. | Methods: Conceptual analysis and comparison of terminology [P-7C30615EAA]. | Blind spots: The general argument about mental disorder is not specific to DCD [P-9ACA0F51E7]. Conceptual work can also understate practical needs that a contested label still helps to meet.
- **lived_experience**: Adults with DCD describe effects on care, education, employment and relationships, and often feel isolated and misunderstood [P-384E52A012]. The 2 surveyed papers include 1 deep-extracted one, so its 10.0% biological, 35.0% psychological and 55.0% social split describes a single study. | Methods: Qualitative interviews about adult life [P-384E52A012]. | Blind spots: Ten participants cannot represent all adults with DCD [P-384E52A012]. No history of psychiatry, bioethics and law, or critical psychiatry paper was surveyed, so rights, consent and critiques of diagnosis are almost unheard here.

### Theory Comparisons
- **Predictive-control (internal modelling) deficit** [mainstream_consensus]: DCD reflects impaired anticipatory control of movement, so that actions are planned and corrected less efficiently [P-0DE0A6B52D]. | Evidence: Meta-analysis of 129 studies supports the pattern and calls it a possible fundamental disruption [P-0DE0A6B52D], and a later review also reports anticipatory-control deficits [P-36ABBDC5BD]. Task type and difficulty often moderate performance, and most evidence compares groups and does not test causation. | Mainstream: It is widely used as a leading hypothesis but not as a complete explanation; one review describes the deficits as probably multifactorial [P-FBFF9B56AE], and debate over the neurocognitive basis continues [P-2B1F1456F3].
- **Task-oriented motor learning model** [mainstream_consensus]: Children with DCD improve when they practise the specific skills they need, more than when therapy targets presumed underlying processes [P-CAEAED9C85]. | Evidence: Task-oriented intervention had a strong pooled effect (dw = 0.89) [P-CAEAED9C85], and motor-based trials improved motor skills overall [P-66D8DF00EB]. Study quality varies [P-23946AECC6], and gains did not extend to participation [P-66D8DF00EB]. | Mainstream: One review recommends against process-oriented approaches for motor performance [P-CAEAED9C85]; a later one treats the comparison as inconclusive because few process-oriented studies were included [P-66D8DF00EB].
- **Shared neurodevelopmental liability and the N+4 model** [active_debate]: Neurodevelopmental conditions share a common underlying liability, with DCD traits represented alongside a general factor and condition-specific factors [P-525C9584B5]. | Evidence: A sample of 995 UK adults was best described by one general factor and four specific factors [P-525C9584B5], and twin data point to genetic overlap among childhood conditions [P-14E00247C7]. A bifactor fit describes trait covariance and does not by itself establish a single cause. | Mainstream: Researchers in this line urge caution about diagnostic entities [P-14E00247C7], but DCD remains a separate category, and condition-specific factors are part of the model itself [P-525C9584B5].
- **Difference view of dyspraxia** [heterodox_minority]: Dyspraxia is a difference and can be a positive part of identity, not simply a medical deficit [P-7F7790A63C]. | Evidence: The view was reported by three UK foundation doctors [P-7F7790A63C], and a thesis sets lived experience against dominant biomedical conceptions [P-A35FC49F7E]. This is strong testimony about meaning, but far too narrow to show how widely the view is held. | Mainstream: Mainstream accounts continue to stress functional impairment, such as adults being excluded from important daily activities [P-35C4276D32]. The two positions can coexist where support does not depend on describing the person as defective.
- **Stigma and participation model** [active_debate]: Much of the burden arises where motor difficulty meets performance norms, stigma and unaccommodating settings [P-E5AADDA953] [P-E0B3A3AE26]. | Evidence: A meta-ethnography of 15 studies [P-E0B3A3AE26] and a pilot study of 8 parents [P-E5AADDA953] support the account. Qualitative designs cannot measure how much disability is social in origin. | Mainstream: Clinical research records poorer social functioning in most studies [P-3A18716C65] but reports it as an effect of the disorder; the authors of the meta-ethnography want services to address social and attitudinal environments [P-E0B3A3AE26].
- **'Clumsy child' and pre-DCD labels** [historical]: Earlier terms such as clumsiness, developmental dyspraxia and sensory integrative dysfunction described overlapping groups of children, and may or may not be equivalent to DCD [P-7C30615EAA]. | Evidence: A conceptual paper questioned their equivalence and linked confusion across fields to the introduction of the DCD category [P-7C30615EAA]. The corpus contains no dedicated historical study, so the older concepts are seen only second-hand. | Mainstream: A clinical review presents DCD as a newer name for a long-recognised condition and notes continuing variation in terms [P-DE0AA6E355]; every stakeholder group in an Australian survey was more familiar with 'dyspraxia' [P-BD5CE36208].
