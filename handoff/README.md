# External Agent Research Handoff Kit (Gemini & Claude — Zero Local CLI Needed)

This folder lets you use your **Gemini Deep Research / Gemini Pro** and **Claude Research / Claude Opus** subscriptions for **high-leverage intellectual research** — finding landmark interdisciplinary sources that biomedical APIs miss, synthesizing cross-disciplinary hubs, and running independent cross-model epistemic audits — **without needing to run anything locally on your computer**.

Every file you upload to `handoff/to_review/` (via the **GitHub web interface** or **attaching directly in Antigravity chat**) stays quarantined as **`to_review`** until deterministic verification & head-to-head review pass.

---

## How To Run Without a Local Terminal (GitHub Web UI or Chat)

1. **Pick a prompt file** from `handoff/outbox/<slug>/` on GitHub (click the file → click **Download** or **Copy raw file**).
2. **Run it in Gemini or Claude** (using the recommended model below).
3. **Upload the JSON output** either:
   - Directly on GitHub: open `handoff/to_review/` → click **Add file → Upload files** (or **Create new file** and paste) → commit to `main`, **OR**
   - Attach/paste it directly in our Antigravity chat and say *"Ingest `<slug>`"*.
4. **I handle all backend verification, relevance triage, citation checking, refreshes, and GitHub Pages publishing automatically.**

---

## Recommended High-Value Research Workflow (No Grunt Work!)

Instead of using premium LLMs as transcription clerks on noisy pre-fetched abstracts, route each subscription to what it actually does best:

| Track | Prompt File (`handoff/outbox/<slug>/`) | Upload Target (`handoff/to_review/`) | Recommended Subscription | What It Actually Does |
|---|---|---|---|---|
| **A. Deep Research Scout** *(Recommended First!)* | `00_research_scout_prompt.md` | `<slug>.scout.json` | **Gemini Deep Research** or **Claude Research (Web Search)** | **Searches the real scholarly web** to discover 15–25 strictly primary-focus landmarks (especially Philosophy of Psychiatry, Sociology, History, Lived Experience, books, and heterodox critiques that PubMed misses). We verify every DOI/URL automatically and merge them into the bibliography! |
| **B. Executive Hub Synthesis** | `02_synthesis_bundle.md` | `<slug>.hub_draft.json` | **Claude Opus / Sonnet** *(or Gemini 2.5 Pro)* | Synthesizes the verified primary-focus evidence packet into nuanced cross-disciplinary prose, 7-discipline framing comparisons, and mainstream-vs-fringe tables with strict `[P-...]` citations. |
| **C. Independent Epistemic Audit** | `03_audit_bundle.md` | `<slug>.audit_draft.json` | **Fresh chat in the OPPOSITE model** | Skeptically spot-checks claims against source evidence, flags disciplinary blind spots, and scores fairness independently. |
| *(Optional)* **D. Focused Core Extraction** | `01_extraction_bundle.md` | `<slug>.extractions.json` | **Gemini 2.5 Pro** | Only needed when extracting verbatim quotes from a compact **Agent 2.5 relevance-filtered** primary core (32 strictly primary works, zero off-topic noise). |

---

## Automatic Bibliography Freshness & Page Refresh

Whenever new verified sources from a **Deep Research Scout** (`<slug>.scout.json`) or deep survey are merged into `data/dossiers/<slug>/bibliography.json`:
- Every downstream page (`Data Analysis`, `Main Hub`, `Novice`, `Intermediate`, `Expert`, `Audit`) automatically switches its status indicator from **Up to date** (green) to **Outdated** (amber) with the exact reason (e.g., `Bibliography updated (265 → 284 works)`).
- Every page toolbar shows an explicit **Refresh** button so you always know which pages reflect the latest bibliography and can refresh them cleanly.

---

## Current Pilot Status (`hoarding_disorder`)

- **Stage 1 Pilot Result:** Your uploaded `hoarding_disorder.extractions.json` achieved **100.0% verbatim quote verification (76/76 exact matches!)** vs. the 99.9% internal Wave 1 baseline — proving external Gemini/Claude extraction quality matches internal runs.
- **What the Pilot Revealed & What We Fixed:** Inspecting `hoarding_disorder` exposed off-target/manifestation leakage (e.g., generic SEP *Desire* and two dog-serology papers in the top 44). We built **Agent 2.5 (Primary Relevance Triage)** across all 100 dossiers so core packets now strictly prioritize primary-focus literature, and added **Track A (`00_research_scout_prompt.md`)** so Gemini Deep Research / Claude Research actually searches for missing interdisciplinary landmarks.

See [`handoff/to_review/REVIEW_QUEUE.md`](to_review/REVIEW_QUEUE.md) for live status of all items in review.
