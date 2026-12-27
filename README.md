# Nosology Atlas

An interactive **psychiatric diagnosis mapper** and **autonomous 6-agent interdisciplinary meta-research platform**.

Explore **100 prevalence-ranked conditions** (80 core DSM-5-TR / ICD-11 diagnoses, 13 flagged contested/emerging constructs such as Complex PTSD and Occupational Burnout, and 7 historical constructs such as Hysteria and Dementia Praecox) across an interactive comorbidity network—then click any condition to launch a fully autonomous, transparently audited research pipeline producing an **11-module Diagnosis Dossier** calibrated for **Novice**, **Intermediate**, and **Expert** readers.

> *Research framing:* Nosology Atlas is an interdisciplinary meta-research tool for scholarly and educational exploration—not clinical diagnosis or medical advice.

---

## Quick Start (Local App)

### 1. Configure Python & Environment
**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
copy .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY (or configure OpenAI / Gemini / local Ollama)
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### 2. Build Frontend & Launch Unified Local Server
```bash
npm --prefix frontend install
npm --prefix frontend run build
python -m backend.cli serve
# Open http://127.0.0.1:8742/
```

*(For hot-reload frontend development, run `python -m backend.cli serve` in one terminal and `npm --prefix frontend run dev` in another at `http://localhost:5173/`.)*

---

## The Six Autonomous Agents

Pipeline execution runs deterministically in the order **`Agent 1` (Atlas) → `Agent 2 → Agent 3 → Agent 5 → Agent 4 → Agent 6`** so real computed bibliometrics feed directly into narrative synthesis:

| Agent | Module | Role |
|---|---|---|
| **Agent 1** | `backend/agents/nosology.py` | Seeds & ranks psychiatric diagnoses, contested/emerging constructs, and historical categories by prevalence, builds the baseline comorbidity graph, and expands the catalog live on demand. |
| **Agent 2** | `backend/agents/discovery.py` | Runs a **6-track stratified search** across OpenAlex & Europe PMC (Mainstream Clinical, Neurobiology/Genetics, Psychology/Therapy, Social/Cultural/Historical, Philosophy of Psychiatry, Critical/Lived-Experience & Heterodox/Fringe) and retrieves open-access full-text XML. |
| **Agent 3** | `backend/agents/extraction.py` | Mines structured evidence, biopsychosocial weights, study design, sample sizes, comorbidities, and **programmatically verified verbatim quotes** from every paper. |
| **Agent 5** | `backend/agents/analysis.py` | Computes deterministic Python/NetworkX analytics: multi-decade publication curves, **empirical cross-discipline citation matrix & cohesion score**, BPS divergence by discipline/era, evidence pyramid, **WEIRD geographic bias index**, and upgrades comorbidity links to `literature_verified`. |
| **Agent 4** | `backend/agents/synthesis.py` | Synthesizes all **11 dossier modules** (Validity, Controversy, Biopsychosocial Balance, History, Interdisciplinary Interfaces, Mainstream vs. Heterodox vs. Fringe, Nosology & Heterogeneity, Evidence Quality, Treatment Landscape, Cross-Cultural/WEIRD Variance, Lived Experience) synchronized across **Novice**, **Intermediate**, and **Expert** tiers. |
| **Agent 6** | `backend/agents/audit.py` | Replaces manual review queues with a two-layer **Audit Scorecard**: mechanical verification of 100% of citation IDs & verbatim quotes + independent epistemic spot-checks of claims, disciplinary balance, fringe fairness, and cross-tier consistency, with a bounded single-pass auto-repair loop. |

---

## Depth & Cost Controls

Every research run is disk-cached (free reruns), token-metered, and protected by a hard USD cap:
- **Standard Survey:** ~35–50 papers across 6 tracks · ~60–100s · ~\$0.35–\$0.75 (default Claude Haiku + Sonnet routing)
- **Deep Dossier:** ~80–120 papers with extensive Europe PMC full-text XML & deep citation resolution · ~2–4 min · ~\$1.40–\$2.60
- Re-run individual stages (`analysis`, `synthesis`, or `audit`) from the UI without re-fetching papers.

---

## Static Publishing (Zero-Backend Export)

Export the full Atlas plus every completed Diagnosis Dossier (charts, literature catalogs, interactive Novice/Intermediate/Expert switcher, and Audit Scorecards) to a standalone static website ready for GitHub Pages or Netlify:

```bash
python -m backend.cli export-static --out dist-static
```

---

## CLI Utilities & Tests

```bash
# Seed or refresh Agent 1's catalog
python -m backend.cli seed

# Run the 6-agent pipeline from CLI
python -m backend.cli research major_depressive_disorder --depth standard --max-cost 1.00

# Run automated test suite
pytest -v
```
