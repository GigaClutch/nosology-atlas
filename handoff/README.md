# External Agent Research Handoff Kit (Gemini & Claude)

This folder lets you offload the token-heavy judgment stages (**Stage 1: Paper Extraction**, **Stage 2: Executive Hub Synthesis**, and **Stage 3: Independent Skeptical Audit**) to your **Gemini** and **Claude** premium subscriptions, while keeping all deterministic verification (exact verbatim quote matching, Agent 5 bibliometrics, citation-ID hard gates, and Storage v2 commits) strictly local and programmatic.

Every external output you drop into `handoff/to_review/` stays **explicitly marked `to_review`** until you inspect the benchmark report (`python -m backend.handoff review <slug>`) and run `approve`.

---

## Recommended Model Routing (Cross-Model Independence!)

| Stage | Output File to Drop in `handoff/to_review/` | Recommended Subscription / Model | Why This Model Fits |
|---|---|---|---|
| **1. Evidence Extraction** (`01_extraction_bundle.md`) | `<slug>.extractions.json` | **Gemini 2.5 Pro** *(or Claude Opus/Sonnet)* | Gemini's 1M-token window ingests all 44 core papers in **one single upload** with zero chunking and strong verbatim quote copying. |
| **2. Executive Hub Synthesis** (`02_synthesis_bundle.md`) | `<slug>.hub_draft.json` | **Claude Opus / Sonnet** *(or Gemini 2.5 Pro)* | Excels at nuanced cross-disciplinary prose, philosophy-of-psychiatry framing, and strict `[P-...]` citation fidelity. |
| **3. Independent Skeptical Audit** (`03_audit_bundle.md`) | `<slug>.audit_draft.json` | **Fresh chat in the OPPOSITE model** *(e.g. Gemini if Claude wrote Stage 2, or Claude if Gemini wrote Stage 2)* | True cross-model, fresh-context epistemic independence — catches subtle overstatements and disciplinary bias! |

---

## 4-Step Workflow (First Pilot Run)

A complete first-run pilot bundle is already exported for **`hoarding_disorder`** (265 surveyed papers, 20 open-access full texts, 1,043 empirical citation links):

### Step 1 — Run Stage 1 (Paper Extraction) in Gemini or Claude
1. Open a new chat in **Gemini Pro** (recommended) or **Claude**.
2. Upload/attach `handoff/outbox/hoarding_disorder/01_extraction_bundle.md` and send:
   > `Follow the instructions in the attached file exactly and return ONLY the valid JSON array.`
3. Save the JSON reply as:
   `handoff/to_review/hoarding_disorder.extractions.json`
   *(Markdown ` ```json ` fences are automatically stripped on ingest — no manual cleanup needed.)*
4. Run the local deterministic validator & Agent 5 analyzer:
   ```bash
   .venv/bin/python -m backend.handoff ingest
   ```
   This programmatically verifies every verbatim quote against cached source texts, computes full Agent 5 bibliometrics (7×7 citation matrix, BPS weights, WEIRD bias, Research Depth Score), updates `handoff/to_review/REVIEW_QUEUE.md`, and exports **`handoff/outbox/hoarding_disorder/02_synthesis_bundle.md`**.

### Step 2 — Run Stage 2 (Executive Hub Synthesis) in Claude or Gemini
1. Open a **new chat** in **Claude Opus/Sonnet** (recommended) or **Gemini Pro**.
2. Upload/attach `handoff/outbox/hoarding_disorder/02_synthesis_bundle.md` and send:
   > `Follow the instructions in the attached file exactly and return ONLY the valid JSON object.`
3. Save the JSON reply as:
   `handoff/to_review/hoarding_disorder.hub_draft.json`
4. Run:
   ```bash
   .venv/bin/python -m backend.handoff ingest
   ```
   This runs the **hard mechanical citation gate** (verifying 100% of `[P-...]` IDs exist in the catalog and all 11 dimensions are present) and exports **`handoff/outbox/hoarding_disorder/03_audit_bundle.md`**.

### Step 3 — Run Stage 3 (Independent Audit) in a Fresh Opposite-Model Chat
1. Open a **brand-new chat** in the **opposite model** from Stage 2.
2. Upload/attach `handoff/outbox/hoarding_disorder/03_audit_bundle.md` and send:
   > `Audit the attached draft skeptically following the exact JSON schema.`
3. Save the JSON reply as:
   `handoff/to_review/hoarding_disorder.audit_draft.json`
   *(If the auditor flags an unsupported or overstated claim and suggests surgical edits, apply them to `hoarding_disorder.hub_draft.json` or re-run `ingest`.)*
4. Run:
   ```bash
   .venv/bin/python -m backend.handoff ingest
   ```

### Step 4 — Review Performance vs. Internal Baseline & Approve
```bash
# Compare this external run head-to-head against our internal Wave 1 baseline:
.venv/bin/python -m backend.handoff review hoarding_disorder

# Once satisfied (or after updating prompts based on review), commit atomically:
.venv/bin/python -m backend.handoff approve hoarding_disorder
```

---

## Exporting Additional Conditions

```bash
# Export any single condition (or multiple slugs) into handoff/outbox/<slug>/:
.venv/bin/python -m backend.handoff export specific_learning_disorder body_dysmorphic_disorder

# Check all items waiting in handoff/to_review/:
.venv/bin/python -m backend.handoff status
```
