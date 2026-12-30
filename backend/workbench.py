"""Scheduled Dual-Agent Workbench Coordinator (Claude + Gemini 5-Hour Cadence).

Manages a single self-contained sandbox folder (`handoff/workbench/`) that can be
safely shared with external Claude and Gemini scheduled runs without giving them
access to the rest of the repository:

- Zero collisions: external agents NEVER edit `QUEUE.json`, `QUEUE.md`, or `packets/`.
  Each remaining diagnosis is statically assigned an alternating `author_model`
  (`claude` or `gemini`, 50/50 across every wave) and the opposite `auditor_model`.
  Completion is signaled strictly by dropping the stage's JSON output into
  `outputs/<slug>/<stage_file>.json` (or `.json.txt`).
- Cross-model epistemic independence: Stage 3 (`audit`) and Stage 5 (`re_audit`)
  are always assigned to `auditor_model != author_model`.
- Deterministic Python advancement: `advance` ingests new JSON outputs into
  `data/cache/staging/`, runs relevance triage + verbatim quote checks + Agent 5
  bibliometrics + mechanical citation gates, emits the next self-contained packet
  under `packets/<slug>/`, and promotes Grade A/B hubs via `publish`.

Usage:
    python -m backend.workbench init [--reset-queue]
    python -m backend.workbench advance [--auto-publish] [--min-score 80.0]
    python -m backend.workbench status
    python -m backend.workbench publish [<slug> ...]
"""

from __future__ import annotations

import argparse
import asyncio
import json
import shutil
from collections.abc import Awaitable, Callable
from pathlib import Path
from typing import Any

from backend.agents.analysis import build_verified_edges_from_updates
from backend.agents.audit import (
    RawEpistemicAudit,
    compute_base_scorecard,
    run_mechanical_audit_core_hub,
)
from backend.agents.discovery import select_stratified_core_papers
from backend.agents.nosology import seed_atlas_if_empty
from backend.agents.relevance import score_corpus_relevance
from backend.bulk import (
    WAVE2_SLUGS,
    WAVE3_SLUGS,
    WAVE4_SLUGS,
    _parse_hub_draft,
    cmd_analyze,
    cmd_commit,
    cmd_mech_audit,
    slug_work_dir,
)
from backend.config import ROOT_DIR, settings
from backend.db import AtlasDB
from backend.handoff import (
    PROMPTS_DIR,
    _get_staging_store,
    _staging_root,
    _verify_and_merge_scout_sources,
    strip_json_fences,
)
from backend.models import (
    APPROACH_LABELS,
    DISCIPLINE_LABELS,
    DISCIPLINE_TO_APPROACH,
    PaperRecord,
    utc_now_iso,
)
from backend.storage.dossier_store import DossierStore, atomic_write_json, atomic_write_text

WORKBENCH_DIR = ROOT_DIR / "handoff" / "workbench"
SCHEMA_VERSION = "workbench-v1"
QUOTA_BUDGET_PER_RUN = 4.0

# Finish-first priority order (lower index = run first)
PRIORITY_ORDER: list[str] = [
    "re_audit",
    "audit",
    "repair",
    "synthesize",
    "extract",
    "scout",
]

QUOTA_POINTS: dict[str, float] = {
    "re_audit": 2.0,
    "audit": 2.0,
    "repair": 1.5,
    "synthesize": 2.0,
    "extract": 3.0,
    "scout": 1.0,
}

AUTHOR_STAGES: set[str] = {"scout", "extract", "synthesize", "repair"}
AUDITOR_STAGES: set[str] = {"audit", "re_audit"}
TERMINAL_STAGES: set[str] = {"ready_to_publish", "published", "needs_human_review"}

STAGE_SPECS: dict[str, tuple[str, str]] = {
    "scout": ("00_scout_packet.md", "00_scout.json"),
    "extract": ("01_extract_packet.md", "01_extractions.json"),
    "synthesize": ("02_synthesis_packet.md", "02_hub_draft.json"),
    "audit": ("03_audit_packet.md", "03_audit_draft.json"),
    "repair": ("04_repair_packet.md", "04_hub_revised.json"),
    "re_audit": ("05_reaudit_packet.md", "05_audit_revised.json"),
}

PROMPT_FILES: tuple[str, ...] = (
    "00_research_scout.md",
    "01_extract_papers.md",
    "02_synthesize_hub.md",
    "03_independent_audit.md",
    "04_repair_hub.md",
)

ScoutVerifierFn = Callable[
    [AtlasDB, DossierStore, str, list[dict[str, Any]]],
    Awaitable[dict[str, Any]],
]


def _paths(workbench_dir: Path) -> dict[str, Path]:
    return {
        "root": workbench_dir,
        "prompts": workbench_dir / "prompts",
        "packets": workbench_dir / "packets",
        "outputs": workbench_dir / "outputs",
        "logs": workbench_dir / "logs",
        "queue_json": workbench_dir / "QUEUE.json",
        "queue_md": workbench_dir / "QUEUE.md",
    }


def _ensure_workbench_dirs(workbench_dir: Path) -> dict[str, Path]:
    p = _paths(workbench_dir)
    for key in ("root", "prompts", "packets", "outputs", "logs"):
        p[key].mkdir(parents=True, exist_ok=True)
    gitkeep = p["outputs"] / ".gitkeep"
    if not gitkeep.exists():
        gitkeep.write_text("", encoding="utf-8")
    for agent_name in ("claude", "gemini"):
        log_path = p["logs"] / f"{agent_name}_log.md"
        if not log_path.exists():
            label = agent_name.capitalize()
            atomic_write_text(
                log_path,
                (
                    f"# {label} Scheduled Workbench Log\n\n"
                    f"Append one concise markdown bullet per completed task or 5-hour run below. "
                    f"Only {label} writes to this file.\n\n"
                    "| UTC Timestamp | Slug | Stage | Output File | Notes |\n"
                    "|---|---|---|---|---|\n"
                ),
            )
    return p


def _workbench_prompt_text(filename: str, slug: str | None = None, out_name: str | None = None) -> str:
    """Load a canonical prompt template adapted cleanly for the self-contained workbench sandbox."""
    txt = (PROMPTS_DIR / filename).read_text(encoding="utf-8")
    target = f"outputs/{slug}/{out_name}" if (slug and out_name) else "outputs/<slug>/<stage_file>.json"
    txt = txt.replace("External Deep Research & Primary Source Scout (Gemini Deep Research / Claude Research)", "Interdisciplinary Primary Source Scout (Regular Web Search)")
    txt = txt.replace("Use web search / Deep Research to find **15–25", "Use **regular Web Search** (Deep Research is NOT required) to find **12–20")
    txt = txt.replace("`handoff/to_review/<slug>.scout.json` (or attach it directly in chat).", f"`{target}`.")
    txt = txt.replace("(`<slug>.audit_draft.json`)", f"(`{out_name or '03_audit_draft.json'}`)")
    return txt.strip()


def sync_prompts_into_workbench(workbench_dir: Path = WORKBENCH_DIR) -> list[str]:
    """Copy workbench-adapted prompt templates into `handoff/workbench/prompts/` so the folder is 100% self-contained."""
    p = _ensure_workbench_dirs(workbench_dir)
    copied: list[str] = []
    for fname in PROMPT_FILES:
        src = PROMPTS_DIR / fname
        if src.exists():
            dst = p["prompts"] / fname
            atomic_write_text(dst, _workbench_prompt_text(fname) + "\n")
            copied.append(fname)
    return copied


def _wave_for_slug(slug: str) -> str:
    if slug in WAVE2_SLUGS:
        return "wave2"
    if slug in WAVE3_SLUGS:
        return "wave3"
    if slug in WAVE4_SLUGS:
        return "wave4"
    return "other"


def _assigned_agent(stage: str, author_model: str, auditor_model: str) -> str:
    if stage in AUTHOR_STAGES:
        return author_model
    if stage in AUDITOR_STAGES:
        return auditor_model
    return "none"


def _priority_rank(stage: str) -> int:
    try:
        return PRIORITY_ORDER.index(stage) + 1
    except ValueError:
        return 99


def _apply_stage_fields(entry: dict[str, Any], stage: str) -> None:
    slug = entry["slug"]
    entry["stage"] = stage
    entry["assigned_to"] = _assigned_agent(stage, entry["author_model"], entry["auditor_model"])
    entry["priority_rank"] = _priority_rank(stage)
    entry["quota_points"] = QUOTA_POINTS.get(stage, 0.0)
    if stage in STAGE_SPECS:
        pkt, out = STAGE_SPECS[stage]
        entry["packet_file"] = f"packets/{slug}/{pkt}"
        entry["expected_output"] = f"outputs/{slug}/{out}"
    else:
        entry["packet_file"] = None
        entry["expected_output"] = None
    entry["updated_at"] = utc_now_iso()


def _find_output_file(outputs_dir: Path, slug: str, canonical_name: str) -> Path | None:
    """Locate an agent's dropped JSON output, tolerating `.json.txt` exports."""
    slug_dir = outputs_dir / slug
    candidates = [
        slug_dir / canonical_name,
        slug_dir / f"{canonical_name}.txt",
    ]
    for cand in candidates:
        if cand.exists() and cand.is_file() and cand.stat().st_size >= 2:
            return cand
    return None


def _load_queue(workbench_dir: Path) -> dict[str, Any]:
    qpath = _paths(workbench_dir)["queue_json"]
    if not qpath.exists():
        raise FileNotFoundError(
            f"Workbench queue not initialized at {qpath}. Run `python -m backend.workbench init` first."
        )
    return json.loads(qpath.read_text(encoding="utf-8"))


def _compute_queue_summary(items: list[dict[str, Any]], outputs_dir: Path) -> dict[str, Any]:
    by_stage: dict[str, int] = {}
    ready_claude = 0
    ready_gemini = 0
    pending_advance = 0
    for it in items:
        st = str(it.get("stage") or "scout")
        by_stage[st] = by_stage.get(st, 0) + 1
        assigned = it.get("assigned_to")
        if st in STAGE_SPECS:
            _, out_name = STAGE_SPECS[st]
            has_out = _find_output_file(outputs_dir, it["slug"], out_name) is not None
            if has_out:
                pending_advance += 1
            elif assigned == "claude":
                ready_claude += 1
            elif assigned == "gemini":
                ready_gemini += 1
    return {
        "total_items": len(items),
        "by_stage": by_stage,
        "ready_for_claude": ready_claude,
        "ready_for_gemini": ready_gemini,
        "awaiting_backend_advance": pending_advance,
        "ready_to_publish": by_stage.get("ready_to_publish", 0),
        "published": by_stage.get("published", 0),
        "needs_human_review": by_stage.get("needs_human_review", 0),
    }


def _save_queue(workbench_dir: Path, data: dict[str, Any]) -> None:
    p = _paths(workbench_dir)
    data["updated_at"] = utc_now_iso()
    data["summary"] = _compute_queue_summary(data.get("items") or [], p["outputs"])
    atomic_write_json(p["queue_json"], data)
    _render_queue_md(workbench_dir, data)


def _render_queue_md(workbench_dir: Path, data: dict[str, Any]) -> None:
    p = _paths(workbench_dir)
    items: list[dict[str, Any]] = data.get("items") or []
    summary = data.get("summary") or {}
    by_stage = summary.get("by_stage") or {}

    def _ready_for(agent: str) -> list[dict[str, Any]]:
        cands: list[dict[str, Any]] = []
        for idx, it in enumerate(items):
            st = it.get("stage", "")
            if it.get("assigned_to") != agent or st not in STAGE_SPECS:
                continue
            _, out_name = STAGE_SPECS[st]
            if _find_output_file(p["outputs"], it["slug"], out_name) is not None:
                continue
            cands.append((_priority_rank(st), idx, it))
        cands.sort(key=lambda t: (t[0], t[1]))
        return [t[2] for t in cands]

    claude_next = _ready_for("claude")[:10]
    gemini_next = _ready_for("gemini")[:10]

    lines = [
        "# Nosology Atlas — Scheduled Dual-Agent Workbench Queue",
        "",
        f"- **Updated (UTC):** `{data.get('updated_at', '')}`",
        f"- **Total Queued Diagnoses:** **{summary.get('total_items', len(items))}**",
        f"- **Ready for Claude:** **{summary.get('ready_for_claude', 0)}** | "
        f"**Ready for Gemini:** **{summary.get('ready_for_gemini', 0)}** | "
        f"**Awaiting Backend Advance:** **{summary.get('awaiting_backend_advance', 0)}**",
        f"- **Ready to Publish:** **{summary.get('ready_to_publish', 0)}** | "
        f"**Published:** **{summary.get('published', 0)}** | "
        f"**Needs Human Review:** **{summary.get('needs_human_review', 0)}**",
        f"- **Stage Breakdown:** "
        + (", ".join(f"`{k}`: {v}" for k, v in sorted(by_stage.items())) or "none"),
        "",
        "> **Agents:** Do NOT edit this file or `QUEUE.json`. Only read `QUEUE.json` (or this file), pick tasks assigned to you whose `expected_output` does not exist yet, read the `packet_file`, write strictly to `expected_output`, and append one row to your own log under `logs/`.",
        "",
        "## Next Up for Claude (Finish-First Priority)",
        "| # | Slug | Wave | Stage | Pts | Packet to Read | Output File to Write |",
        "|---|---|---|---|---|---|---|",
    ]
    if claude_next:
        for i, it in enumerate(claude_next, 1):
            lines.append(
                f"| {i} | `{it['slug']}` | {it['wave']} | `{it['stage']}` | {it['quota_points']} "
                f"| `{it['packet_file']}` | `{it['expected_output']}` |"
            )
    else:
        lines.append("| — | *(none pending — waiting on backend advance or complete)* | — | — | — | — | — |")

    lines.extend(
        [
            "",
            "## Next Up for Gemini (Finish-First Priority)",
            "| # | Slug | Wave | Stage | Pts | Packet to Read | Output File to Write |",
            "|---|---|---|---|---|---|---|",
        ]
    )
    if gemini_next:
        for i, it in enumerate(gemini_next, 1):
            lines.append(
                f"| {i} | `{it['slug']}` | {it['wave']} | `{it['stage']}` | {it['quota_points']} "
                f"| `{it['packet_file']}` | `{it['expected_output']}` |"
            )
    else:
        lines.append("| — | *(none pending — waiting on backend advance or complete)* | — | — | — | — | — |")

    lines.extend(
        [
            "",
            "## Full Queue (All Remaining Diagnoses)",
            "| # | Slug | Diagnosis | Wave | Author | Auditor | Stage | Assigned To | Papers | Notes |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
    )
    for i, it in enumerate(items, 1):
        st = it.get("stage", "")
        note = ""
        if it.get("last_error"):
            note = f"ERR: {str(it['last_error'])[:60]}"
        elif st in STAGE_SPECS and _find_output_file(p["outputs"], it["slug"], STAGE_SPECS[st][1]):
            note = "Output dropped (awaiting advance)"
        elif it.get("metrics", {}).get("audit_final"):
            af = it["metrics"]["audit_final"]
            note = f"Grade {af.get('grade', '?')} ({af.get('score', '?')})"
        elif it.get("metrics", {}).get("audit"):
            a1 = it["metrics"]["audit"]
            note = f"Audit1 {a1.get('grade', '?')} ({a1.get('score', '?')})"
        lines.append(
            f"| {i} | `{it['slug']}` | {it['name']} | {it['wave']} | `{it['author_model']}` | `{it['auditor_model']}` "
            f"| **`{st}`** | `{it['assigned_to']}` | {it.get('papers_surveyed', 0)} | {note} |"
        )
    lines.append("")
    atomic_write_text(p["queue_md"], "\n".join(lines))


def _write_scout_packet(
    db: AtlasDB,
    store: DossierStore,
    slug: str,
    packet_path: Path,
    author_model: str,
) -> int:
    """Emit self-contained Stage 0 Scout packet with 4-Approach x 17-Discipline Gap Report."""
    node = db.get_diagnosis(slug)
    if not node:
        raise KeyError(f"Diagnosis '{slug}' not found.")
    bib = store.read_bibliography(slug)
    papers: list[PaperRecord] = bib[0] if bib else []
    if papers and all(p.relevance_score == 0.0 and not p.relevance_reason for p in papers):
        score_corpus_relevance(papers, node)

    primary_papers = [p for p in papers if p.relevance_tier == "core_primary"]
    disc_primary: dict[str, int] = {k: 0 for k in DISCIPLINE_LABELS}
    approach_primary: dict[str, int] = {k: 0 for k in APPROACH_LABELS}
    for p in primary_papers:
        if p.primary_discipline in disc_primary:
            disc_primary[p.primary_discipline] += 1
            app = DISCIPLINE_TO_APPROACH.get(p.primary_discipline)
            if app in approach_primary:
                approach_primary[app] += 1

    prompt_tpl = _workbench_prompt_text("00_research_scout.md", slug, STAGE_SPECS["scout"][1])

    approach_lines = [
        f"- **{APPROACH_LABELS[app]}** (`{app}`): {approach_primary[app]} primary-focus works"
        for app in APPROACH_LABELS
    ]

    gap_lines: list[str] = []
    for k, label in DISCIPLINE_LABELS.items():
        cnt = disc_primary.get(k, 0)
        app = DISCIPLINE_TO_APPROACH.get(k, "biological")
        flag = (
            "HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES"
            if cnt < 6
            else ("MODERATE — ADD KEY MONOGRAPHS/REVIEWS" if cnt < 16 else "WELL COVERED — ONLY ADD MISSING LANDMARKS")
        )
        gap_lines.append(f"- **{label}** (`{k}`, approach=`{app}`): {cnt} primary works → *{flag}*")

    top_existing = sorted(primary_papers, key=lambda p: (-p.citation_count, -(p.year or 0)))[:25]
    existing_lines = [
        f"- ({p.year or 'n.d.'}) {p.title[:110]} [{p.primary_discipline}]"
        for p in top_existing
    ]

    header = [
        f"# WORKBENCH TASK — STAGE 0: RESEARCH SCOUT (`{slug}`)",
        f"- **Assigned Agent:** `{author_model}`",
        "- **Web Search Mode:** **Regular Web Search ONLY** (Deep Research mode is NOT needed — stay concise and quota-efficient).",
        f"- **Exact Output Path (write ONLY this file):** `outputs/{slug}/00_scout.json`",
        "- **Target Volume:** 12–20 strictly primary-focus, verified scholarly sources targeting the HIGH PRIORITY GAPS below.",
        "",
        "---",
        "",
        prompt_tpl.strip(),
        "",
        "---",
        "",
        f"# TARGET DIAGNOSIS: {node.name} (`{slug}`)",
        f"- **Status:** `{node.status.value}` | **Cluster:** `{node.cluster.value}` | **Prevalence:** {node.prevalence_display}",
        f"- **DSM-5-TR:** {node.dsm5_code or 'N/A'} | **ICD-11:** {node.icd11_code or 'N/A'} | **HiTOP:** {node.hitop_spectrum or 'N/A'}",
        f"- **Summary:** {node.short_summary}",
        f"- **Current Bibliography:** {len(papers)} total works ({len(primary_papers)} primary-focus works)",
        "",
        "## CURRENT COVERAGE BY BROAD EPISTEMIC APPROACH",
        *approach_lines,
        "",
        "## CURRENT DISCIPLINARY COVERAGE & GAP REPORT (17 GRANULAR DISCIPLINES)",
        *gap_lines,
        "",
        "## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)",
        *(existing_lines or ["- *(none yet)*"]),
        "",
        f"Write ONLY the valid JSON array to: `outputs/{slug}/00_scout.json`",
        "",
    ]
    atomic_write_text(packet_path, "\n".join(header))
    return len(papers)


def _write_extract_packet(
    db: AtlasDB,
    staging_store: DossierStore,
    slug: str,
    packet_path: Path,
    author_model: str,
    *,
    max_core_papers: int = 44,
) -> dict[str, Any]:
    """Emit self-contained Stage 1 extraction packet prioritizing verified non-off-topic scout landmarks."""
    node = db.get_diagnosis(slug)
    if not node:
        raise KeyError(f"Diagnosis '{slug}' not found.")
    bib = staging_store.read_bibliography(slug)
    if not bib:
        raise ValueError(f"No staged bibliography for '{slug}'.")
    papers, _, _ = bib
    if papers and any(p.relevance_score == 0.0 and not p.relevance_reason for p in papers):
        score_corpus_relevance(papers, node)

    # Prioritize up to 18 verified, non-off-topic scout landmarks with substantive text so humanities/social gaps get deep-extracted
    scout_candidates = [
        p
        for p in papers
        if p.retrieval_track == "external_research_scout"
        and p.relevance_tier != "peripheral_off_topic"
        and len((p.abstract or "").strip()) >= 40
        and "citation seen only" not in (p.abstract or "").lower()
    ]
    scout_candidates.sort(
        key=lambda p: (
            1 if DISCIPLINE_TO_APPROACH.get(p.primary_discipline) in ("philosophical", "social") else 0,
            p.relevance_score or 0.0,
            p.citation_count,
        ),
        reverse=True,
    )
    priority_ids = {p.id for p in scout_candidates[:18]}

    core_papers = select_stratified_core_papers(
        papers,
        target=max_core_papers,
        priority_ids=priority_ids,
        node=node,
    )
    texts_dir = settings.cache_dir / "texts" / slug
    prompt_tpl = _workbench_prompt_text("01_extract_papers.md", slug, STAGE_SPECS["extract"][1])

    disc_counts: dict[str, int] = {}
    rel_counts: dict[str, int] = {}
    scout_included = 0
    for p in core_papers:
        disc_counts[p.primary_discipline] = disc_counts.get(p.primary_discipline, 0) + 1
        rel_counts[p.relevance_tier] = rel_counts.get(p.relevance_tier, 0) + 1
        if p.retrieval_track == "external_research_scout":
            scout_included += 1

    lines: list[str] = [
        f"# WORKBENCH TASK — STAGE 1: EVIDENCE EXTRACTION (`{slug}`)",
        f"- **Assigned Agent:** `{author_model}`",
        "- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Extract strictly from the `SOURCE_TEXT` blocks below.",
        f"- **Exact Output Path (write ONLY this file):** `outputs/{slug}/01_extractions.json`",
        f"- **Papers in Packet:** {len(core_papers)} (including {scout_included} scouted landmarks) across {len(disc_counts)} disciplines",
        "",
        "---",
        "",
        prompt_tpl.strip(),
        "",
        "---",
        "",
        f"# TARGET DIAGNOSIS: {node.name} (`{slug}`)",
        f"- **Status:** `{node.status.value}` | **Cluster:** `{node.cluster.value}` | **Prevalence:** {node.prevalence_display}",
        f"- **DSM-5-TR:** {node.dsm5_code or 'N/A'} | **ICD-11:** {node.icd11_code or 'N/A'} | **HiTOP:** {node.hitop_spectrum or 'N/A'}",
        f"- **Summary:** {node.short_summary}",
        f"- **Total Corpus Surveyed:** {len(papers)} works | **Core Packet:** {len(core_papers)} works across {len(disc_counts)} disciplines",
        "- **Relevance Mix:** " + ", ".join(f"{k}: {v}" for k, v in sorted(rel_counts.items())),
        "- **Discipline Mix:** "
        + ", ".join(f"{DISCIPLINE_LABELS.get(k, k)}: {v}" for k, v in sorted(disc_counts.items())),
        "",
        f"Write ONLY the valid JSON array to: `outputs/{slug}/01_extractions.json`",
        "",
        "---",
        "",
        "## SOURCE PAPERS TO EXTRACT",
        "",
    ]

    for idx, p in enumerate(core_papers, start=1):
        txt_file = texts_dir / f"{p.id}.txt"
        source_text = (
            txt_file.read_text(encoding="utf-8")[:4200]
            if txt_file.exists()
            else (p.abstract or p.title)[:2500]
        )
        authors_s = ", ".join(p.authors[:4]) + (" et al." if len(p.authors) > 4 else "")
        lines.extend(
            [
                f"### Paper {idx}/{len(core_papers)} — `{p.id}`",
                f"- **paper_id:** `{p.id}`",
                f"- **Title:** {p.title}",
                f"- **Authors:** {authors_s or 'Unknown'} ({p.year or 'n.d.'}) · **Venue:** {p.venue or 'Scholarly source'}",
                f"- **Relevance (Agent 2.5):** `{p.relevance_tier}` ({p.relevance_score}/100 — {p.relevance_reason or 'Primary focus'})",
                f"- **Discipline Hint:** `{p.primary_discipline}` | **Track:** `{p.retrieval_track}` | **Design Hint:** `{p.study_type_hint}` | **Citations:** {p.citation_count} | **Text Depth:** `{p.text_depth}`",
                "- **SOURCE_TEXT (copy verbatim quotes strictly from inside this block):**",
                "```text",
                source_text.strip(),
                "```",
                "",
            ]
        )

    atomic_write_text(packet_path, "\n".join(lines))
    return {
        "core_packet_size": len(core_papers),
        "disciplines_in_packet": len(disc_counts),
        "scout_landmarks_included": scout_included,
    }


def _write_synthesis_packet(slug: str, packet_path: Path, author_model: str) -> None:
    prompt_tpl = _workbench_prompt_text("02_synthesize_hub.md", slug, STAGE_SPECS["synthesize"][1])
    evidence_md = (slug_work_dir(slug) / "evidence_packet.md").read_text(encoding="utf-8")
    content = (
        f"# WORKBENCH TASK — STAGE 2: EXECUTIVE HUB SYNTHESIS (`{slug}`)\n"
        f"- **Assigned Agent:** `{author_model}`\n"
        "- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Ground every number and claim strictly in the Analytics & Verified Paper Catalog below.\n"
        f"- **Exact Output Path (write ONLY this file):** `outputs/{slug}/02_hub_draft.json`\n"
        f"- **Set `model_used`:** `\"{author_model}-workbench\"` (or your exact model name) and `\"revision_count\": 0`\n\n"
        "---\n\n"
        f"{prompt_tpl.strip()}\n\n"
        "---\n\n"
        f"{evidence_md.strip()}\n"
    )
    atomic_write_text(packet_path, content)


def _write_audit_packet(
    slug: str,
    packet_path: Path,
    auditor_model: str,
    *,
    is_reaudit: bool = False,
    prior_audit: dict[str, Any] | None = None,
) -> None:
    out_file = "05_audit_revised.json" if is_reaudit else "03_audit_draft.json"
    prompt_tpl = _workbench_prompt_text("03_independent_audit.md", slug, out_file)
    audit_md = (slug_work_dir(slug) / "audit_bundle.md").read_text(encoding="utf-8")
    stage_label = "STAGE 5: INDEPENDENT RE-AUDIT (POST-REPAIR)" if is_reaudit else "STAGE 3: INDEPENDENT SKEPTICAL AUDIT"
    prior_block = ""
    if is_reaudit and prior_audit:
        caveats = prior_audit.get("flagged_caveats") or []
        bad_checks = [
            sc
            for sc in (prior_audit.get("claim_spot_checks") or [])
            if sc.get("verdict") in ("unsupported", "overstated")
        ]
        prior_lines = ["## Prior Audit Issues To Verify Fixed (Re-Audit Checklist)"]
        for sc in bad_checks:
            prior_lines.append(
                f"- [{sc.get('verdict')}] ({sc.get('module_id')}, {sc.get('cited_paper_id')}): {sc.get('claim')} — {sc.get('note')}"
            )
        for c in caveats[:12]:
            prior_lines.append(f"- Caveat: {c}")
        prior_block = "\n".join(prior_lines) + "\n\n---\n\n"

    content = (
        f"# WORKBENCH TASK — {stage_label} (`{slug}`)\n"
        f"- **Assigned Agent (Independent Auditor):** `{auditor_model}`\n"
        "- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Verify every claim strictly against the Analytics & Source Paper Digest below.\n"
        f"- **Exact Output Path (write ONLY this file):** `outputs/{slug}/{out_file}`\n"
        f"- **Optional Field:** Include `\"model_used\": \"{auditor_model}-workbench\"` in your JSON object if helpful (extra metadata is preserved).\n\n"
        "---\n\n"
        f"{prompt_tpl.strip()}\n\n"
        "---\n\n"
        f"{prior_block}"
        f"{audit_md.strip()}\n"
    )
    atomic_write_text(packet_path, content)


def _write_repair_packet(
    slug: str,
    packet_path: Path,
    author_model: str,
    *,
    mech_result: dict[str, Any] | None = None,
    audit_data: dict[str, Any] | None = None,
) -> None:
    prompt_tpl = _workbench_prompt_text("04_repair_hub.md", slug, STAGE_SPECS["repair"][1])
    wdir = slug_work_dir(slug)
    hub_json_txt = (wdir / "hub_draft.json").read_text(encoding="utf-8")
    audit_md = (wdir / "audit_bundle.md").read_text(encoding="utf-8")

    feedback_parts: list[str] = ["## Issues To Repair"]
    if mech_result and not mech_result.get("passed", True):
        feedback_parts.extend(
            [
                "### Mechanical Gate Failures (MUST FIX)",
                f"- Invalid citation IDs: `{mech_result.get('invalid_citation_ids', [])}`",
                f"- Flagged sections: `{mech_result.get('flagged_sections', [])}`",
                "",
            ]
        )
    if audit_data:
        feedback_parts.extend(
            [
                "### Independent Auditor Feedback (Agent 6)",
                "```json",
                json.dumps(audit_data, indent=2, ensure_ascii=False),
                "```",
                "",
            ]
        )

    content = (
        f"# WORKBENCH TASK — STAGE 4: TARGETED HUB REPAIR (`{slug}`)\n"
        f"- **Assigned Agent:** `{author_model}`\n"
        "- **Web Search Mode:** **DISABLED / DO NOT SEARCH THE WEB.** Patch strictly from the Analytics & Source Paper Digest below.\n"
        f"- **Exact Output Path (write ONLY this file):** `outputs/{slug}/04_hub_revised.json`\n"
        "- **Requirement:** Increment `revision_count` by +1 and resolve EVERY flagged issue below.\n\n"
        "---\n\n"
        f"{prompt_tpl.strip()}\n\n"
        "---\n\n"
        + "\n".join(feedback_parts)
        + "\n---\n\n"
        "## Prior Executive Hub Draft (`02_hub_draft.json`)\n"
        "```json\n"
        f"{hub_json_txt.strip()}\n"
        "```\n\n"
        "---\n\n"
        f"{audit_md.strip()}\n"
    )
    atomic_write_text(packet_path, content)


def _ordered_remaining_slugs(db: AtlasDB, store: DossierStore) -> list[str]:
    """Return all diagnoses not yet at core_hub/complete_with_tiers level in Wave 2 -> Wave 3 -> Wave 4 -> rank order."""
    all_nodes = db.list_diagnoses()
    valid_ids = {n.id for n in all_nodes}
    already_full: set[str] = set()
    for n in all_nodes:
        m = store.read_manifest(n.id)
        if m and m.research_level in ("core_hub", "complete_with_tiers"):
            already_full.add(n.id)

    ordered: list[str] = []
    seen: set[str] = set()
    for group in (WAVE2_SLUGS, WAVE3_SLUGS, WAVE4_SLUGS):
        for s in group:
            if s in valid_ids and s not in already_full and s not in seen:
                ordered.append(s)
                seen.add(s)
    for n in sorted(all_nodes, key=lambda d: (d.prevalence_rank, d.id)):
        if n.id not in already_full and n.id not in seen:
            ordered.append(n.id)
            seen.add(n.id)
    return ordered


def init_workbench(
    db: AtlasDB,
    store: DossierStore,
    *,
    workbench_dir: Path = WORKBENCH_DIR,
    reset_queue: bool = False,
    include_slugs: list[str] | None = None,
) -> dict[str, Any]:
    """Initialize `handoff/workbench/` with prompts, alternating Claude/Gemini queue, and Stage 0 scout packets."""
    p = _ensure_workbench_dirs(workbench_dir)
    copied_prompts = sync_prompts_into_workbench(workbench_dir)

    existing_by_slug: dict[str, dict[str, Any]] = {}
    if not reset_queue and p["queue_json"].exists():
        prev = json.loads(p["queue_json"].read_text(encoding="utf-8"))
        for it in prev.get("items") or []:
            existing_by_slug[it["slug"]] = it

    target_slugs = include_slugs if include_slugs is not None else _ordered_remaining_slugs(db, store)
    target_set = set(target_slugs)
    if reset_queue and p["packets"].exists():
        for child in p["packets"].iterdir():
            if child.is_dir() and child.name not in target_set:
                shutil.rmtree(child)
    node_map = {n.id: n for n in db.list_diagnoses()}

    items: list[dict[str, Any]] = []
    packets_generated = 0
    for idx, slug in enumerate(target_slugs):
        node = node_map.get(slug)
        if not node:
            continue
        if slug in existing_by_slug:
            entry = existing_by_slug[slug]
        else:
            author = "claude" if idx % 2 == 0 else "gemini"
            auditor = "gemini" if author == "claude" else "claude"
            entry = {
                "slug": slug,
                "name": node.name,
                "wave": _wave_for_slug(slug),
                "author_model": author,
                "auditor_model": auditor,
                "papers_surveyed": 0,
                "metrics": {},
                "last_error": None,
            }
            _apply_stage_fields(entry, "scout")

        if entry.get("stage") == "scout":
            pkt_dir = p["packets"] / slug
            pkt_dir.mkdir(parents=True, exist_ok=True)
            papers_n = _write_scout_packet(
                db,
                store,
                slug,
                pkt_dir / STAGE_SPECS["scout"][0],
                entry["author_model"],
            )
            entry["papers_surveyed"] = papers_n
            packets_generated += 1

        items.append(entry)

    queue_data = {
        "schema_version": SCHEMA_VERSION,
        "updated_at": utc_now_iso(),
        "quota_budget_per_run": QUOTA_BUDGET_PER_RUN,
        "quota_points": QUOTA_POINTS,
        "priority_order": PRIORITY_ORDER,
        "stage_ownership": {
            "author_stages": sorted(AUTHOR_STAGES),
            "auditor_stages": sorted(AUDITOR_STAGES),
            "terminal_stages": sorted(TERMINAL_STAGES),
        },
        "items": items,
    }
    _save_queue(workbench_dir, queue_data)

    claude_authored = sum(1 for it in items if it["author_model"] == "claude")
    gemini_authored = sum(1 for it in items if it["author_model"] == "gemini")
    return {
        "workbench_dir": str(workbench_dir),
        "total_queued": len(items),
        "claude_authored": claude_authored,
        "gemini_authored": gemini_authored,
        "scout_packets_generated": packets_generated,
        "prompts_synced": copied_prompts,
        "queue_json": str(p["queue_json"]),
        "queue_md": str(p["queue_md"]),
    }


def _evaluate_audit_payload(
    store: DossierStore,
    slug: str,
    audit_payload: dict[str, Any],
) -> tuple[Any, RawEpistemicAudit, list[Any], list[Any]]:
    """Validate an external audit payload against the staged dossier and compute its base scorecard."""
    bib = store.read_bibliography(slug)
    an = store.read_analysis(slug)
    if not bib or not an:
        raise ValueError(f"Missing staged bibliography/analysis for '{slug}'.")
    papers, exts, _ = bib
    analysis = an[0]
    wdir = slug_work_dir(slug)
    hub_data = json.loads((wdir / "hub_draft.json").read_text(encoding="utf-8"))
    hub = _parse_hub_draft(slug, analysis.run_id, analysis, hub_data)
    mech, _ = run_mechanical_audit_core_hub(hub=hub, papers=papers, extractions=exts, analysis=analysis)
    raw_ep = RawEpistemicAudit.model_validate(audit_payload)
    scorecard, _ = compute_base_scorecard(
        diagnosis_id=slug,
        run_id=analysis.run_id,
        mech=mech,
        raw_epistemic=raw_ep,
        papers=papers,
        auto_repaired=hub.revision_count > 0,
    )
    unsupported = [sc for sc in raw_ep.claim_spot_checks if sc.verdict == "unsupported"]
    overstated = [sc for sc in raw_ep.claim_spot_checks if sc.verdict == "overstated"]
    return scorecard, raw_ep, unsupported, overstated


async def advance_workbench(
    db: AtlasDB,
    store: DossierStore,
    *,
    workbench_dir: Path = WORKBENCH_DIR,
    auto_publish: bool = False,
    min_publish_score: float = 80.0,
    max_core_papers: int = 44,
    scout_verifier: ScoutVerifierFn | None = None,
) -> dict[str, Any]:
    """Scan `outputs/` for completed agent JSONs, validate in staging, and emit next-stage packets."""
    p = _ensure_workbench_dirs(workbench_dir)
    queue = _load_queue(workbench_dir)
    items: list[dict[str, Any]] = queue.get("items") or []
    verifier = scout_verifier or _verify_and_merge_scout_sources

    advanced: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []

    for entry in items:
        slug = entry["slug"]
        for _ in range(6):
            stage = entry.get("stage", "")
            if stage not in STAGE_SPECS:
                break
            _, out_name = STAGE_SPECS[stage]
            out_path = _find_output_file(p["outputs"], slug, out_name)
            if out_path is None:
                break

            pkt_dir = p["packets"] / slug
            pkt_dir.mkdir(parents=True, exist_ok=True)
            staging_store = _get_staging_store(store, slug)

            try:
                parsed = strip_json_fences(out_path.read_text(encoding="utf-8"))
                entry["last_error"] = None

                if stage == "scout":
                    scout_list = parsed if isinstance(parsed, list) else (parsed.get("sources") or [])
                    res = await verifier(db, staging_store, slug, scout_list)
                    ext_info = _write_extract_packet(
                        db,
                        staging_store,
                        slug,
                        pkt_dir / STAGE_SPECS["extract"][0],
                        entry["author_model"],
                        max_core_papers=max_core_papers,
                    )
                    entry["papers_surveyed"] = res.get("new_total_papers", entry.get("papers_surveyed", 0))
                    entry.setdefault("metrics", {})["scout"] = {
                        **res,
                        **ext_info,
                        "ingested_at": utc_now_iso(),
                    }
                    _apply_stage_fields(entry, "extract")
                    advanced.append({"slug": slug, "from": "scout", "to": "extract", **res, **ext_info})

                elif stage == "extract":
                    wdir = slug_work_dir(slug)
                    atomic_write_json(wdir / "extractions.json", parsed)
                    res = await cmd_analyze(
                        db,
                        staging_store,
                        slug,
                        persist_edges=False,
                        default_model_used=f"{entry['author_model']}-workbench",
                    )
                    _write_synthesis_packet(slug, pkt_dir / STAGE_SPECS["synthesize"][0], entry["author_model"])
                    entry.setdefault("metrics", {})["extract"] = {
                        "extractions": res["extractions"],
                        "quotes_verified": res["quotes_verified"],
                        "quotes_total": res["quotes_total"],
                        "quote_pass_rate": res["quote_pass_rate"],
                        "validity_index": res["validity_index"],
                        "controversy_index": res["controversy_index"],
                        "cohesion": res["cohesion"],
                        "ingested_at": utc_now_iso(),
                    }
                    _apply_stage_fields(entry, "synthesize")
                    advanced.append({"slug": slug, "from": "extract", "to": "synthesize", **res})

                elif stage == "synthesize":
                    if not isinstance(parsed, dict):
                        raise ValueError("02_hub_draft.json must be a JSON object.")
                    parsed.setdefault("model_used", f"{entry['author_model']}-workbench")
                    wdir = slug_work_dir(slug)
                    atomic_write_json(wdir / "hub_draft.json", parsed)
                    res = cmd_mech_audit(db, staging_store, slug)
                    entry.setdefault("metrics", {})["synthesize"] = {
                        "passed": res["passed"],
                        "invalid_citation_ids": res["invalid_citation_ids"],
                        "citations_valid": res["citations_valid"],
                        "citations_total": res["citations_total"],
                        "quotes_verified": res["quotes_verified"],
                        "quotes_total": res["quotes_total"],
                        "ingested_at": utc_now_iso(),
                    }
                    if res["passed"]:
                        _write_audit_packet(
                            slug,
                            pkt_dir / STAGE_SPECS["audit"][0],
                            entry["auditor_model"],
                            is_reaudit=False,
                        )
                        _apply_stage_fields(entry, "audit")
                        advanced.append({"slug": slug, "from": "synthesize", "to": "audit", "passed": True})
                    else:
                        _write_repair_packet(
                            slug,
                            pkt_dir / STAGE_SPECS["repair"][0],
                            entry["author_model"],
                            mech_result=res,
                        )
                        _apply_stage_fields(entry, "repair")
                        advanced.append(
                            {
                                "slug": slug,
                                "from": "synthesize",
                                "to": "repair",
                                "passed": False,
                                "invalid_citation_ids": res["invalid_citation_ids"],
                            }
                        )

                elif stage == "audit":
                    if not isinstance(parsed, dict):
                        raise ValueError("03_audit_draft.json must be a JSON object.")
                    parsed.setdefault("model_used", f"{entry['auditor_model']}-workbench")
                    wdir = slug_work_dir(slug)
                    atomic_write_json(wdir / "audit_draft.json", parsed)
                    scorecard, raw_ep, unsupported, overstated = _evaluate_audit_payload(
                        staging_store, slug, parsed
                    )
                    entry.setdefault("metrics", {})["audit"] = {
                        "score": scorecard.overall_score,
                        "grade": scorecard.grade,
                        "disciplinary_balance": raw_ep.disciplinary_balance_score,
                        "fringe_fairness": raw_ep.fringe_fairness_score,
                        "tier_consistency": raw_ep.tier_consistency_score,
                        "spot_checks": len(raw_ep.claim_spot_checks),
                        "unsupported": len(unsupported),
                        "overstated": len(overstated),
                        "ingested_at": utc_now_iso(),
                    }
                    clean_pass = (
                        len(raw_ep.claim_spot_checks) >= 6
                        and len(unsupported) == 0
                        and len(overstated) == 0
                        and scorecard.overall_score >= min_publish_score
                        and raw_ep.disciplinary_balance_score >= 75.0
                        and raw_ep.tier_consistency_score >= 75.0
                    )
                    if clean_pass:
                        entry.setdefault("metrics", {})["audit_final"] = entry["metrics"]["audit"]
                        _apply_stage_fields(entry, "ready_to_publish")
                        advanced.append(
                            {
                                "slug": slug,
                                "from": "audit",
                                "to": "ready_to_publish",
                                "score": scorecard.overall_score,
                                "grade": scorecard.grade,
                            }
                        )
                    else:
                        _write_repair_packet(
                            slug,
                            pkt_dir / STAGE_SPECS["repair"][0],
                            entry["author_model"],
                            audit_data=parsed,
                        )
                        _apply_stage_fields(entry, "repair")
                        advanced.append(
                            {
                                "slug": slug,
                                "from": "audit",
                                "to": "repair",
                                "score": scorecard.overall_score,
                                "unsupported": len(unsupported),
                                "overstated": len(overstated),
                            }
                        )

                elif stage == "repair":
                    if not isinstance(parsed, dict):
                        raise ValueError("04_hub_revised.json must be a JSON object.")
                    parsed.setdefault("model_used", f"{entry['author_model']}-workbench")
                    parsed["revision_count"] = max(1, int(parsed.get("revision_count") or 1))
                    wdir = slug_work_dir(slug)
                    atomic_write_json(wdir / "hub_draft.json", parsed)
                    res = cmd_mech_audit(db, staging_store, slug)
                    entry.setdefault("metrics", {})["repair"] = {
                        "passed": res["passed"],
                        "invalid_citation_ids": res["invalid_citation_ids"],
                        "citations_valid": res["citations_valid"],
                        "citations_total": res["citations_total"],
                        "ingested_at": utc_now_iso(),
                    }
                    if res["passed"]:
                        prior_audit = None
                        prior_path = wdir / "audit_draft.json"
                        if prior_path.exists():
                            prior_audit = json.loads(prior_path.read_text(encoding="utf-8"))
                        _write_audit_packet(
                            slug,
                            pkt_dir / STAGE_SPECS["re_audit"][0],
                            entry["auditor_model"],
                            is_reaudit=True,
                            prior_audit=prior_audit,
                        )
                        _apply_stage_fields(entry, "re_audit")
                        advanced.append({"slug": slug, "from": "repair", "to": "re_audit", "passed": True})
                    else:
                        entry["last_error"] = f"Repair failed mechanical gate: {res['invalid_citation_ids']}"
                        _apply_stage_fields(entry, "needs_human_review")
                        advanced.append(
                            {
                                "slug": slug,
                                "from": "repair",
                                "to": "needs_human_review",
                                "invalid_citation_ids": res["invalid_citation_ids"],
                            }
                        )

                elif stage == "re_audit":
                    if not isinstance(parsed, dict):
                        raise ValueError("05_audit_revised.json must be a JSON object.")
                    parsed.setdefault("model_used", f"{entry['auditor_model']}-workbench")
                    wdir = slug_work_dir(slug)
                    atomic_write_json(wdir / "audit_draft.json", parsed)
                    scorecard, raw_ep, unsupported, overstated = _evaluate_audit_payload(
                        staging_store, slug, parsed
                    )
                    entry.setdefault("metrics", {})["audit_final"] = {
                        "score": scorecard.overall_score,
                        "grade": scorecard.grade,
                        "disciplinary_balance": raw_ep.disciplinary_balance_score,
                        "fringe_fairness": raw_ep.fringe_fairness_score,
                        "tier_consistency": raw_ep.tier_consistency_score,
                        "spot_checks": len(raw_ep.claim_spot_checks),
                        "unsupported": len(unsupported),
                        "overstated": len(overstated),
                        "ingested_at": utc_now_iso(),
                    }
                    final_pass = (
                        len(raw_ep.claim_spot_checks) >= 6
                        and len(unsupported) == 0
                        and scorecard.overall_score >= min_publish_score
                    )
                    if final_pass:
                        _apply_stage_fields(entry, "ready_to_publish")
                        advanced.append(
                            {
                                "slug": slug,
                                "from": "re_audit",
                                "to": "ready_to_publish",
                                "score": scorecard.overall_score,
                                "grade": scorecard.grade,
                            }
                        )
                    else:
                        entry["last_error"] = (
                            f"Re-audit below publish threshold: score={scorecard.overall_score}, "
                            f"unsupported={len(unsupported)}, spot_checks={len(raw_ep.claim_spot_checks)}"
                        )
                        _apply_stage_fields(entry, "needs_human_review")
                        advanced.append(
                            {
                                "slug": slug,
                                "from": "re_audit",
                                "to": "needs_human_review",
                                "score": scorecard.overall_score,
                                "unsupported": len(unsupported),
                            }
                        )

            except Exception as exc:
                entry["last_error"] = str(exc)
                errors.append({"slug": slug, "stage": stage, "file": str(out_path.name), "error": str(exc)})
                break

    _save_queue(workbench_dir, queue)

    published: list[dict[str, Any]] = []
    if auto_publish:
        pub_res = publish_ready(db, store, workbench_dir=workbench_dir)
        published = pub_res["published"]
        errors.extend(pub_res["errors"])

    refreshed = _load_queue(workbench_dir)
    return {
        "advanced": advanced,
        "published": published,
        "errors": errors,
        "summary": refreshed.get("summary") or {},
    }


def _promote_staged_to_live(store: DossierStore, slug: str) -> None:
    """Atomically promote a staged dossier directory from `data/cache/staging/<slug>/` into live `store`."""
    staging_store = DossierStore(root_dir=_staging_root())
    staged_dir = staging_store.diag_dir(slug)
    live_dir = store.diag_dir(slug)
    if staged_dir.exists() and (staged_dir / "manifest.json").exists():
        live_dir.parent.mkdir(parents=True, exist_ok=True)
        tmp_live = live_dir.parent / f".{slug}.promote_tmp"
        if tmp_live.exists():
            shutil.rmtree(tmp_live)
        shutil.copytree(staged_dir, tmp_live)
        backup_dir = live_dir.parent / f".{slug}.promote_bak"
        if backup_dir.exists():
            shutil.rmtree(backup_dir)
        if live_dir.exists():
            live_dir.replace(backup_dir)
        try:
            tmp_live.replace(live_dir)
        except Exception:
            if backup_dir.exists() and not live_dir.exists():
                backup_dir.replace(live_dir)
            raise
        if backup_dir.exists():
            shutil.rmtree(backup_dir)


def publish_ready(
    db: AtlasDB,
    store: DossierStore,
    *,
    workbench_dir: Path = WORKBENCH_DIR,
    slugs: list[str] | None = None,
) -> dict[str, Any]:
    """Commit all `ready_to_publish` (or explicitly selected) workbench diagnoses into live Storage v2 + SQLite."""
    queue = _load_queue(workbench_dir)
    items: list[dict[str, Any]] = queue.get("items") or []
    target_set = set(slugs) if slugs else None

    published: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []

    for entry in items:
        slug = entry["slug"]
        if target_set is not None and slug not in target_set:
            continue
        if entry.get("stage") != "ready_to_publish":
            continue
        try:
            _promote_staged_to_live(store, slug)
            an_res = store.read_analysis(slug)
            if an_res:
                analysis, verified_edges, _, _ = an_res
                edges_to_save = verified_edges or build_verified_edges_from_updates(slug, analysis.comorbidity_updates)
                if edges_to_save:
                    db.upsert_edges_bulk(edges_to_save)
                    db.recompute_graph_metrics()

            res = cmd_commit(db, store, slug)

            staging_store = DossierStore(root_dir=_staging_root())
            staged_dir = staging_store.diag_dir(slug)
            if staged_dir.exists():
                shutil.rmtree(staged_dir)

            entry.setdefault("metrics", {})["published"] = {
                "audit_score": res["audit_score"],
                "audit_grade": res["audit_grade"],
                "research_depth_score": res["research_depth_score"],
                "citations": res["citations"],
                "quotes": res["quotes"],
                "published_at": utc_now_iso(),
            }
            entry["last_error"] = None
            _apply_stage_fields(entry, "published")
            published.append(res)
        except Exception as exc:
            entry["last_error"] = str(exc)
            errors.append({"slug": slug, "stage": "publish", "error": str(exc)})

    _save_queue(workbench_dir, queue)
    return {"published": published, "errors": errors, "summary": queue.get("summary") or {}}


def workbench_status(workbench_dir: Path = WORKBENCH_DIR) -> dict[str, Any]:
    """Return a concise status snapshot of the scheduled dual-agent workbench."""
    p = _paths(workbench_dir)
    queue = _load_queue(workbench_dir)
    summary = _compute_queue_summary(queue.get("items") or [], p["outputs"])
    return {
        "workbench_dir": str(workbench_dir),
        "updated_at": queue.get("updated_at"),
        "summary": summary,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="nosology-workbench",
        description="Scheduled 5-Hour Dual-Agent (Claude + Gemini) Workbench Coordinator",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Initialize handoff/workbench/ with queue, prompts, and Stage 0 scout packets")
    p_init.add_argument("--reset-queue", action="store_true", help="Rebuild QUEUE.json from scratch (resets ownership/stages)")

    p_adv = sub.add_parser("advance", help="Ingest completed agent JSON outputs, verify in staging, and generate next packets")
    p_adv.add_argument("--auto-publish", action="store_true", help="Automatically commit ready_to_publish hubs into live data/dossiers/")
    p_adv.add_argument("--min-score", type=float, default=80.0, help="Minimum audit score for ready_to_publish (default: 80.0)")
    p_adv.add_argument("--core", type=int, default=44, help="Max core papers in Stage 1 extract packet (default: 44)")

    sub.add_parser("status", help="Display current workbench queue summary")

    p_pub = sub.add_parser("publish", help="Commit ready_to_publish diagnoses into live Storage v2 + SQLite")
    p_pub.add_argument("slugs", nargs="*", help="Optional specific slugs to publish (default: all ready_to_publish)")

    args = parser.parse_args()
    db = AtlasDB()
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=True)
    store = DossierStore()

    if args.cmd == "init":
        print(json.dumps(init_workbench(db, store, reset_queue=args.reset_queue), indent=2))
        return

    if args.cmd == "advance":
        res = asyncio.run(
            advance_workbench(
                db,
                store,
                auto_publish=args.auto_publish,
                min_publish_score=args.min_score,
                max_core_papers=args.core,
            )
        )
        print(json.dumps(res, indent=2))
        return

    if args.cmd == "status":
        print(json.dumps(workbench_status(), indent=2))
        return

    if args.cmd == "publish":
        print(json.dumps(publish_ready(db, store, slugs=args.slugs or None), indent=2))
        return


if __name__ == "__main__":
    main()
