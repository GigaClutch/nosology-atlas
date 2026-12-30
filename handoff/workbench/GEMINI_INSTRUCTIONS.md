# Gemini Scheduled Workbench Instructions (5-Hour Cadence)

> **For the User:** Point your scheduled Gemini session **strictly to this single folder (`handoff/workbench/`)** and paste the **Standing Prompt** below as its recurring 5-hour instruction. Gemini never needs access to the rest of the repository.

---

## Copy-Paste Standing Prompt (5-Hour Scheduled Run)

```text
You are running a scheduled 5-hour research shift inside the `handoff/workbench/` folder for Nosology Atlas.

Follow `GEMINI_INSTRUCTIONS.md` strictly:
1. Read `QUEUE.json` (read-only — NEVER edit `QUEUE.json`, `QUEUE.md`, `prompts/`, `packets/`, or `logs/claude_log.md`).
2. Find all items where `"assigned_to": "gemini"` AND where the item's `expected_output` file (and `.txt` variant) does NOT already exist inside `outputs/`.
3. Sort eligible items by Finish-First priority:
   `re_audit` (2.0 pts) > `audit` (2.0 pts) > `repair` (1.5 pts) > `synthesize` (2.0 pts) > `extract` (3.0 pts) > `scout` (1.0 pt),
   breaking ties by order in `QUEUE.json` (Wave 2 -> Wave 3 -> Wave 4).
4. Execute eligible tasks up to a budget of **4.0 Quota Points** for this 5-hour shift (always complete at least 1 full task if any is eligible; stop before starting a task that would push the run over 4.0 pts).
5. For each task:
   - Read the exact `packet_file` specified in `QUEUE.json`.
   - Use **regular Web Search ONLY** on `scout` tasks (NEVER Deep Research — regular search is faster and preserves quota). Do **NOT** use Web Search on `extract`, `synthesize`, `audit`, `repair`, or `re_audit` — every source text and metric is already inside the packet.
   - Write ONLY valid, strictly parseable JSON (no markdown commentary outside JSON) to the exact `expected_output` path (creating `outputs/<slug>/` if needed).
   - Append one concise markdown table row to `logs/gemini_log.md`.
6. If zero eligible tasks are available for Gemini, exit cleanly without modifying any files.
```

---

## Strict Sandbox & Zero-Collision Rules

1. **Folder Boundary:** Read and write **only** inside `handoff/workbench/`. Never inspect, modify, or delete files outside this folder.
2. **Read-Only Coordinator Files (NEVER MODIFY):**
   - `QUEUE.json` and `QUEUE.md` (updated exclusively by the Nosology Atlas Python backend).
   - `prompts/*` and `packets/*` (generated exclusively by the Python backend).
   - `README.md`, `CLAUDE_INSTRUCTIONS.md`, `GEMINI_INSTRUCTIONS.md`.
   - `logs/claude_log.md` and any `outputs/<slug>/...` file owned by Claude.
3. **Strict Ownership Enforcement (Cross-Model Independence):**
   - You ONLY work on entries where `"assigned_to": "gemini"`:
     - **Author stages (`scout`, `extract`, `synthesize`, `repair`)** ONLY when `"author_model": "gemini"`.
     - **Independent Audit stages (`audit`, `re_audit`)** ONLY when `"auditor_model": "gemini"` (meaning Claude authored the hub you are auditing!).
   - NEVER write an output file for an item assigned to `"claude"` or `"none"`.
4. **Skip Already-Completed Outputs (Idempotency):**
   - If `outputs/<slug>/<stage_file>.json` (or `.json.txt`) already exists and is non-empty, **skip it immediately** — it is waiting for the backend `advance` job to verify it and generate the next stage's packet.
   - Prefer saving exact `.json` filenames; if an export tool forces `.json.txt`, the backend coordinator still accepts it automatically.

---

## Stage-by-Stage Execution Rules & Quality Gates

| Priority | Stage | Quota Pts | Packet to Read | Output File to Write | Web Search? |
|---|---|---|---|---|---|
| 1 | `re_audit` | 2.0 | `packets/<slug>/05_reaudit_packet.md` | `outputs/<slug>/05_audit_revised.json` | **OFF** |
| 2 | `audit` | 2.0 | `packets/<slug>/03_audit_packet.md` | `outputs/<slug>/03_audit_draft.json` | **OFF** |
| 3 | `repair` | 1.5 | `packets/<slug>/04_repair_packet.md` | `outputs/<slug>/04_hub_revised.json` | **OFF** |
| 4 | `synthesize` | 2.0 | `packets/<slug>/02_synthesis_packet.md` | `outputs/<slug>/02_hub_draft.json` | **OFF** |
| 5 | `extract` | 3.0 | `packets/<slug>/01_extract_packet.md` | `outputs/<slug>/01_extractions.json` | **OFF** |
| 6 | `scout` | 1.0 | `packets/<slug>/00_scout_packet.md` | `outputs/<slug>/00_scout.json` | **Regular Search ONLY** |

### Quality Rules Learned From Pilot Audits
- **Stage 0 (`scout`):** Use regular Web Search (NOT Deep Research) to find **12–20** real, strictly primary-focus scholarly sources targeting the **HIGH PRIORITY GAPS** in the 4-Approach × 17-Discipline Gap Report (especially Philosophy of Psychiatry, Phenomenology, Bioethics/Law, Critical Psychiatry, Sociology, Anthropology, History of Psychiatry, Lived Experience, plus any missing flagship meta-analyses). Always include real DOIs, PMIDs, or verified publisher/PhilArchive/SEP URLs. Never duplicate works listed under `ALREADY INDEXED LANDMARK TITLES`.
- **Stage 1 (`extract`):** Include every single `paper_id` in the packet exactly once. Every `verbatim_excerpts[].quote` MUST be copied **character-for-character** (40–280 chars, exact contiguous substring, zero edits or `[...]`) from that paper's `SOURCE_TEXT` block — our Python verifier rejects altered quotes! Keep `sample_size` as an integer or `null`, and ensure `bps_bio + bps_psycho + bps_social` sums to `1.0`.
- **Stage 2 (`synthesize`) & Stage 4 (`repair`):**
  - Cite ONLY `[P-XXXXXXXXXX]` IDs present verbatim in the packet's catalog/digest.
  - Include all 11 exact `dimension_id`s in `key_takeaways`, 8–12 perspectives spanning all 4 Broad Approaches (never lump `neuroscience` + `genetics`), and 4–6 balanced `theory_comparisons`.
  - Match every Agent 5 metric verbatim; **always state the deep-extracted `bps_denominator_n` beside BPS percentages** (never claim BPS splits represent all surveyed papers, and never infer historical trends from an era with `n < 3`).
  - Preserve clinical terminology (e.g., "clinically significant change" vs. "remission"), include confidence intervals/sample sizes, never overread underpowered nulls as evidence of absence, and include **every** inline `[P-...]` tag inside each item's `citations` array.
  - Set `"model_used": "gemini-external"` (or your exact model ID). On `repair`, increment `"revision_count"` to at least `1` and resolve **every** flagged mechanical/audit issue.
- **Stage 3 (`audit`) & Stage 5 (`re_audit`):**
  - Be genuinely skeptical and adversarial — check chronology, BPS denominators, null-result overclaims, biomedical skew, and whether each cited `[P-...]` paper actually supports the exact sentence citing it.
  - Provide **6–8 diverse `claim_spot_checks`** across key dimensions. If anything is `"unsupported"` or `"overstated"`, give exact replacement wording in `flagged_caveats` so the single-pass repair resolves it cleanly.
  - Include `"model_used": "gemini-external"` in the top-level JSON object.

---

## Logging Format (`logs/gemini_log.md`)

After writing each output JSON file, append **one** row to `logs/gemini_log.md`:

```markdown
| 2026-12-30T16:08:00Z | developmental_coordination_disorder | scout | `outputs/developmental_coordination_disorder/00_scout.json` | 15 primary sources across 8 gap disciplines |
```
