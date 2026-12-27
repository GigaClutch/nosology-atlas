# Nosology Atlas — Architecture Record

## Core Architectural Principles

1. **Autonomous & Audited (No Blocking Human Review Queue):**
   Every diagnosis dossier runs autonomously end-to-end and ships alongside an explicit **Audit Scorecard** produced by Agent 6 (mechanical citation/quote/coverage gates + independent epistemic audit + bounded single-pass auto-repair).
2. **Deterministic Analytics Before Narrative Synthesis (`A2 → A3 → A5 → A4 → A6`):**
   Agent 5 computes publication trajectories, OpenAlex cross-discipline citation matrices, biopsychosocial distributions, WEIRD geographic indices, and literature-verified comorbidity updates *before* Agent 4 synthesizes prose — so narrative claims match quantitative charts verbatim.
3. **Stratified Multi-Discipline Retrieval:**
   Agent 2 executes 6 parallel tracks (Mainstream Clinical, Neurobiology/Genetics, Psychology/Therapy, Social/Cultural/Historical, Philosophy of Psychiatry, Critical/Lived-Experience/Heterodox & Fringe) across OpenAlex and Europe PMC / PubMed so biomedical literature never crowds out competing frameworks.
4. **Synchronized Three-Tier Reader Calibration:**
   All 11 modules are authored simultaneously at **Novice**, **Intermediate**, and **Expert** levels anchored to the same verified `[P-XXXXXXXXXX]` paper catalog and Agent 5 analytics, then audited for cross-tier epistemic consistency.
5. **Atomic SQLite + Static Publishability:**
   All entities live in a single WAL-mode SQLite database (`data/atlas.db`) with disk-cached API/LLM responses (`data/cache/`), eliminating flat-file sync corruption while exporting cleanly via `python -m backend.export_static` into a zero-backend read-only static site.
6. **Provider-Agnostic LLM Gateway:**
   Defaults to Anthropic Claude (`claude-haiku-4-5` for fast paper extraction, `claude-sonnet-4-6` for synthesis & independent audit), with drop-in OpenAI, Gemini, and OpenAI-compatible local server support, SHA-256 disk caching, and hard USD budget caps.
