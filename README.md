# Nosology Atlas

An interactive **psychiatric diagnosis mapper** and **autonomous 6-agent interdisciplinary meta-research platform**.

**Live Web App:** https://gigaclutch.github.io/nosology-atlas/

Explore **100 prevalence-ranked conditions** (80 core DSM-5-TR / ICD-11 diagnoses, 13 flagged contested/emerging constructs such as Complex PTSD, Occupational Burnout, and Pathological Demand Avoidance, and 7 historical constructs such as Hysteria and Dementia Praecox) across an interactive comorbidity network. Click any condition to browse its **separate, standalone documents**:

1. **Main Diagnosis Page (`main.md`)** — Executive Overview & Reference Hub (validity, controversy, biopsychosocial balance, 11-dimension key takeaways, 7-discipline interfaces, mainstream-vs.-fringe table, and comorbidities)
2. **Bibliography (`bibliography.md` + `bibliography.json`)** — Filterable catalog of OpenAlex, NCBI PubMed/PMC, and Stanford Encyclopedia of Philosophy works with verified verbatim excerpts and BibTeX export
3. **Data Analysis (`analysis.md` + `analysis.json`)** — Empirical cross-discipline citation matrix, multi-decade publication curves, biopsychosocial shifts across disciplines & eras, epistemic spectrum, study designs, and WEIRD geographic bias index
4. **On-Demand Reading-Level Pages (`novice.md`, `intermediate.md`, `expert.md`)** — Separate deep 11-module explanations calibrated to each audience, generated on demand with one click rather than forced by default
5. **Independent Audit (`audit.json`)** — Mechanical citation & verbatim quote verification plus independent epistemic spot-checks scoped separately to the base hub and each generated tier

> *Research framing:* Nosology Atlas is an interdisciplinary meta-research tool for scholarly and educational exploration—not clinical diagnosis or medical advice.

---

## Data Storage System (Git-Tracked Storage v2 + SQLite Index)

Every diagnosis lives as clean, separate human-readable documents inside `data/dossiers/<slug>/`:

```text
data/dossiers/<slug>/
├── manifest.json       # Page registry, SHA-256 hashes, audit badges, & tier statuses
├── main.md             # (1) Main Diagnosis Page (Executive Overview & Reference Hub)
├── core_tables.json    # Structured 7-discipline interface & mainstream-vs-fringe rows
├── bibliography.json   # Canonical paper metadata & verified verbatim extractions
├── bibliography.md     # (2) Standalone readable Bibliography
├── analysis.json       # Deterministic bibliometrics & verified comorbidity updates
├── analysis.md         # (3) Standalone Data Analysis report
├── audit.json          # Scoped AuditScorecards (base hub + per-tier audits)
├── novice.md           # (4) On-demand Novice explanation page
├── intermediate.md     # (5) On-demand Intermediate explanation page
└── expert.md           # (6) On-demand Expert monograph page
```

On server/CLI startup, `AtlasDB.sync_dossiers_from_disk()` incrementally indexes only folders whose `manifest_sha256` changed into `data/atlas.db` (ignored by git). On every push to `main`, `.github/workflows/pages.yml` runs `pytest`, type-checks the React app, exports split per-page static bundles, and deploys live to GitHub Pages.

---

## Quick Start (Local Live App)

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
cp .env.example .env               # Add ANTHROPIC_API_KEY (or OpenAI / Gemini / Ollama) and optional OPENALEX_API_KEY
npm --prefix frontend install
npm --prefix frontend run build
python -m backend.cli serve        # Opens live app at http://127.0.0.1:8742/
```

*(You can also connect the public GitHub Pages web app to your local `./run.sh` server via **Connect Backend** in the top bar to run live research and on-demand tier generation right from the browser.)*

---

## CLI Utilities & Tests

```bash
# Seed or refresh Agent 1's catalog & sync disk dossiers
python -m backend.cli seed
python -m backend.cli sync-disk

# Run the Core Hub pipeline (Executive Hub + Bibliography + Data Analysis + Base Audit)
python -m backend.cli research major_depressive_disorder --depth standard --max-cost 1.00

# Generate a single on-demand reading-level page reusing the stored corpus
python -m backend.cli generate-tier major_depressive_disorder --tier novice

# Export split read-only static site (never overwrites frontend/dist/)
python -m backend.cli export-static --out dist-static

# Run automated test suite
pytest -v
```
