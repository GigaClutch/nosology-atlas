"""External Gemini & Claude Handoff Packager and `to_review` Inbox Pipeline.

Lets the user offload token-heavy judgment stages (Stage 1 extraction, Stage 2 hub synthesis,
Stage 3 independent audit) to external Gemini/Claude subscriptions, drop results into
`handoff/to_review/`, run deterministic Python verification + Agent 5 bibliometrics,
benchmark performance against the internal Wave 1 baseline, and approve cleanly into Storage v2.

Usage:
    python -m backend.handoff export <slug> [<slug2> ...]
    python -m backend.handoff ingest
    python -m backend.handoff status
    python -m backend.handoff review <slug>
    python -m backend.handoff approve <slug>
"""

from __future__ import annotations

import argparse
import asyncio
import json
import re
import shutil
import statistics
import sys
from pathlib import Path
from typing import Any

from backend.agents.analysis import build_verified_edges_from_updates
from backend.agents.discovery import select_stratified_core_papers
from backend.agents.nosology import seed_atlas_if_empty
from backend.bulk import cmd_analyze, cmd_commit, cmd_mech_audit, slug_work_dir
from backend.config import ROOT_DIR, settings
from backend.db import AtlasDB
from backend.llm.gateway import extract_json_payload
from backend.models import DISCIPLINE_LABELS, PaperRecord, utc_now_iso
from backend.storage.dossier_store import DossierStore, atomic_write_json, atomic_write_text

HANDOFF_DIR = ROOT_DIR / "handoff"
PROMPTS_DIR = HANDOFF_DIR / "prompts"
OUTBOX_DIR = HANDOFF_DIR / "outbox"
TO_REVIEW_DIR = HANDOFF_DIR / "to_review"
QUEUE_STATE_PATH = TO_REVIEW_DIR / "review_state.json"
QUEUE_MD_PATH = TO_REVIEW_DIR / "REVIEW_QUEUE.md"


def _ensure_dirs() -> None:
    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
    OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
    TO_REVIEW_DIR.mkdir(parents=True, exist_ok=True)


def _staging_root() -> Path:
    root = settings.cache_dir / "staging"
    root.mkdir(parents=True, exist_ok=True)
    return root


def _get_staging_store(live_store: DossierStore, slug: str) -> DossierStore:
    """Return a staging DossierStore under `data/cache/staging/`, seeded from live_store if needed."""
    staging_store = DossierStore(root_dir=_staging_root())
    staged_dir = staging_store.diag_dir(slug)
    live_dir = live_store.diag_dir(slug)
    if not (staged_dir / "manifest.json").exists() and live_dir.exists():
        if staged_dir.exists():
            shutil.rmtree(staged_dir)
        shutil.copytree(live_dir, staged_dir)
    return staging_store


def strip_json_fences(raw_text: str) -> Any:
    """Parse JSON cleanly even when pasted from Gemini/Claude with ```json markdown fences or notes."""
    return extract_json_payload(raw_text)


def _load_queue_state() -> dict[str, Any]:
    _ensure_dirs()
    if not QUEUE_STATE_PATH.exists():
        return {"items": {}, "updated_at": utc_now_iso()}
    return json.loads(QUEUE_STATE_PATH.read_text(encoding="utf-8"))


def _save_queue_state(state: dict[str, Any]) -> None:
    state["updated_at"] = utc_now_iso()
    atomic_write_json(QUEUE_STATE_PATH, state)
    _render_review_queue_md(state)


def _render_review_queue_md(state: dict[str, Any]) -> None:
    items: dict[str, dict[str, Any]] = state.get("items") or {}
    lines = [
        "# External Handoff Review Queue (`to_review`)",
        "",
        f"Updated: `{state.get('updated_at', '')}` · Total tracked handoffs: **{len(items)}**",
        "",
        "| Diagnosis | Review Status | Stage 1 (Extractions) | Stage 2 (Hub Gate) | Stage 3 (Audit) | Next Action |",
        "|---|---|---|---|---|---|",
    ]
    if not items:
        lines.append("| *(none yet)* | — | — | — | — | Run `python -m backend.handoff export <slug>` |")
    else:
        for slug, info in sorted(items.items()):
            st = info.get("review_status", "exported")
            s1 = info.get("stage1") or {}
            s2 = info.get("stage2") or {}
            s3 = info.get("stage3") or {}
            s1_txt = (
                f"{s1.get('extractions', 0)} papers · quotes {s1.get('quotes_verified', 0)}/{s1.get('quotes_total', 0)} "
                f"({round(s1.get('quote_pass_rate', 0) * 100, 1)}%)"
                if s1
                else "Pending"
            )
            s2_txt = (
                f"{'PASS' if s2.get('passed') else 'FAIL'} ({s2.get('citations_valid', 0)}/{s2.get('citations_total', 0)} cites)"
                if s2
                else "Pending"
            )
            s3_txt = (
                f"Score {s3.get('preview_score', '—')} (Bal {s3.get('disciplinary_balance', '—')} / Fringe {s3.get('fringe_fairness', '—')})"
                if s3
                else "Pending"
            )
            next_act = info.get("next_action", "")
            lines.append(f"| `{slug}` | **`{st}`** | {s1_txt} | {s2_txt} | {s3_txt} | {next_act} |")
    lines.append("")
    atomic_write_text(QUEUE_MD_PATH, "\n".join(lines))


def export_research_scout_bundle(
    db: AtlasDB,
    store: DossierStore,
    slug: str,
) -> dict[str, Any]:
    """Export `00_research_scout_prompt.md` showing disciplinary gaps & already-indexed works for Gemini/Claude Deep Research."""
    _ensure_dirs()
    node = db.get_diagnosis(slug)
    if not node:
        raise KeyError(f"Diagnosis '{slug}' not found.")
    bib = store.read_bibliography(slug)
    papers: list[PaperRecord] = bib[0] if bib else []

    from backend.agents.relevance import score_corpus_relevance

    if papers and all(p.relevance_score == 0.0 and not p.relevance_reason for p in papers):
        score_corpus_relevance(papers, node)

    primary_papers = [p for p in papers if p.relevance_tier == "core_primary"]
    disc_primary: dict[str, int] = {k: 0 for k in DISCIPLINE_LABELS}
    for p in primary_papers:
        if p.primary_discipline in disc_primary:
            disc_primary[p.primary_discipline] += 1

    prompt_tpl = (PROMPTS_DIR / "00_research_scout.md").read_text(encoding="utf-8")
    out_dir = OUTBOX_DIR / slug
    out_dir.mkdir(parents=True, exist_ok=True)

    gap_lines: list[str] = []
    for k, label in DISCIPLINE_LABELS.items():
        cnt = disc_primary.get(k, 0)
        flag = "HIGH PRIORITY GAP — NEEDS LANDMARK SOURCES" if cnt < 8 else ("MODERATE — ADD KEY MONOGRAPHS/REVIEWS" if cnt < 20 else "WELL COVERED — ONLY ADD MISSING LANDMARKS")
        gap_lines.append(f"- **{label}** (`{k}`): {cnt} primary-focus works currently indexed → *{flag}*")

    top_existing = sorted(primary_papers, key=lambda p: (-p.citation_count, -(p.year or 0)))[:25]
    existing_lines = [
        f"- ({p.year or 'n.d.'}) {p.title[:110]} [{p.primary_discipline}]"
        for p in top_existing
    ]

    lines = [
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
        "## CURRENT DISCIPLINARY COVERAGE & GAP REPORT",
        *gap_lines,
        "",
        "## ALREADY INDEXED LANDMARK TITLES (DO NOT DUPLICATE)",
        *(existing_lines or ["- *(none yet)*"]),
        "",
        f"Save/upload your JSON array to: `handoff/to_review/{slug}.scout.json` (or attach in chat).",
        "",
    ]

    bundle_path = out_dir / "00_research_scout_prompt.md"
    atomic_write_text(bundle_path, "\n".join(lines))
    return {
        "slug": slug,
        "scout_prompt_path": str(bundle_path),
        "primary_papers_count": len(primary_papers),
        "drop_target": f"handoff/to_review/{slug}.scout.json",
    }


def export_extraction_bundle(
    db: AtlasDB,
    store: DossierStore,
    slug: str,
    *,
    max_core_papers: int = 32,
) -> dict[str, Any]:
    """Export relevance-filtered `01_extraction_bundle.md` + `00_research_scout_prompt.md` for Gemini/Claude."""
    _ensure_dirs()
    node = db.get_diagnosis(slug)
    if not node:
        raise KeyError(f"Diagnosis '{slug}' not found.")
    bib = store.read_bibliography(slug)
    if not bib:
        raise ValueError(f"No bibliography for '{slug}'. Run `python -m backend.bulk discover --slugs {slug} --deep-survey` first.")
    papers, _, _ = bib
    core_papers: list[PaperRecord] = select_stratified_core_papers(papers, target=max_core_papers, node=node)
    texts_dir = settings.cache_dir / "texts" / slug

    scout_info = export_research_scout_bundle(db, store, slug)

    prompt_tpl = (PROMPTS_DIR / "01_extract_papers.md").read_text(encoding="utf-8")
    out_dir = OUTBOX_DIR / slug
    out_dir.mkdir(parents=True, exist_ok=True)

    disc_counts: dict[str, int] = {}
    rel_counts: dict[str, int] = {}
    for p in core_papers:
        disc_counts[p.primary_discipline] = disc_counts.get(p.primary_discipline, 0) + 1
        rel_counts[p.relevance_tier] = rel_counts.get(p.relevance_tier, 0) + 1

    lines: list[str] = [
        prompt_tpl.strip(),
        "",
        "---",
        "",
        f"# TARGET DIAGNOSIS: {node.name} (`{slug}`)",
        f"- **Status:** `{node.status.value}` | **Cluster:** `{node.cluster.value}` | **Prevalence:** {node.prevalence_display}",
        f"- **DSM-5-TR:** {node.dsm5_code or 'N/A'} | **ICD-11:** {node.icd11_code or 'N/A'} | **HiTOP:** {node.hitop_spectrum or 'N/A'}",
        f"- **Summary:** {node.short_summary}",
        f"- **Total Corpus Surveyed:** {len(papers)} verified works | **Relevance-Filtered Primary Core:** {len(core_papers)} works across {len(disc_counts)} disciplines",
        f"- **Relevance Mix (Agent 2.5):** " + ", ".join(f"{k}: {v}" for k, v in sorted(rel_counts.items())),
        f"- **Discipline Mix in This Packet:** "
        + ", ".join(f"{DISCIPLINE_LABELS.get(k, k)}: {v}" for k, v in sorted(disc_counts.items())),
        "",
        f"Save your JSON array output to: `handoff/to_review/{slug}.extractions.json`",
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

    bundle_path = out_dir / "01_extraction_bundle.md"
    atomic_write_text(bundle_path, "\n".join(lines))

    state = _load_queue_state()
    entry = state["items"].setdefault(slug, {"slug": slug, "name": node.name})
    entry["review_status"] = entry.get("review_status") or "exported_stage1"
    entry["papers_surveyed"] = len(papers)
    entry["core_packet_size"] = len(core_papers)
    entry["bundle_scout"] = str(Path(scout_info["scout_prompt_path"]).relative_to(ROOT_DIR))
    entry["bundle_stage1"] = str(bundle_path.relative_to(ROOT_DIR))
    entry["next_action"] = f"Run `00_research_scout_prompt.md` (Deep Research) -> upload `{slug}.scout.json`, OR run Stage 1/2"
    _save_queue_state(state)

    return {
        "slug": slug,
        "papers_surveyed": len(papers),
        "core_packet_size": len(core_papers),
        "relevance_mix": rel_counts,
        "scout_prompt_path": scout_info["scout_prompt_path"],
        "bundle_path": str(bundle_path),
        "bundle_kb": round(bundle_path.stat().st_size / 1024, 1),
        "drop_target": f"handoff/to_review/{slug}.extractions.json",
    }


def _export_synthesis_bundle(slug: str) -> Path:
    prompt_tpl = (PROMPTS_DIR / "02_synthesize_hub.md").read_text(encoding="utf-8")
    packet_path = slug_work_dir(slug) / "evidence_packet.md"
    packet_md = packet_path.read_text(encoding="utf-8")
    out_dir = OUTBOX_DIR / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    bundle_path = out_dir / "02_synthesis_bundle.md"
    content = (
        f"{prompt_tpl.strip()}\n\n---\n\n"
        f"Save your JSON object output to: `handoff/to_review/{slug}.hub_draft.json`\n\n"
        f"---\n\n{packet_md.strip()}\n"
    )
    atomic_write_text(bundle_path, content)
    return bundle_path


def _export_audit_bundle(slug: str) -> Path:
    prompt_tpl = (PROMPTS_DIR / "03_independent_audit.md").read_text(encoding="utf-8")
    audit_md_path = slug_work_dir(slug) / "audit_bundle.md"
    audit_md = audit_md_path.read_text(encoding="utf-8")
    out_dir = OUTBOX_DIR / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    bundle_path = out_dir / "03_audit_bundle.md"
    content = (
        f"{prompt_tpl.strip()}\n\n---\n\n"
        f"Save your JSON object output to: `handoff/to_review/{slug}.audit_draft.json`\n\n"
        f"---\n\n{audit_md.strip()}\n"
    )
    atomic_write_text(bundle_path, content)
    return bundle_path


async def _verify_and_merge_scout_sources(
    db: AtlasDB,
    store: DossierStore,
    slug: str,
    scout_items: list[dict[str, Any]],
) -> dict[str, Any]:
    """Resolve external Deep Research Scout recommendations against Europe PMC / CrossRef, score relevance, and merge into bibliography."""
    import hashlib
    import httpx
    from backend.agents.relevance import score_corpus_relevance

    node = db.get_diagnosis(slug)
    if not node:
        raise KeyError(f"Diagnosis '{slug}' not found.")
    bib = store.read_bibliography(slug)
    existing_papers, existing_exts, _ = bib if bib else ([], [], "")
    seen_dois = {p.doi.lower() for p in existing_papers if p.doi}
    seen_pmids = {p.pmid for p in existing_papers if p.pmid}
    seen_titles = {re.sub(r"[^a-z0-9]+", "", p.title.lower())[:90] for p in existing_papers}

    added: list[PaperRecord] = []
    verified_api = 0
    skipped_dupes = 0

    async with httpx.AsyncClient(
        timeout=httpx.Timeout(20.0, connect=8.0),
        headers={"User-Agent": "NosologyAtlas/1.0 (https://github.com/GigaClutch/nosology-atlas)"},
    ) as client:
        for item in scout_items:
            if not isinstance(item, dict):
                continue
            title = str(item.get("title") or "").strip()
            if not title:
                continue
            tkey = re.sub(r"[^a-z0-9]+", "", title.lower())[:90]
            raw_doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", str(item.get("doi") or "").strip(), flags=re.I)
            raw_pmid = str(item.get("pmid") or "").strip()
            if tkey in seen_titles or (raw_doi and raw_doi.lower() in seen_dois) or (raw_pmid and raw_pmid in seen_pmids):
                skipped_dupes += 1
                continue

            # Attempt live metadata verification via Europe PMC -> OpenAlex (DOI) -> CrossRef (DOI)
            epmc_hit: dict[str, Any] | None = None
            oa_hit: dict[str, Any] | None = None
            cr_hit: dict[str, Any] | None = None
            try:
                q = f'DOI:"{raw_doi}"' if raw_doi else (f"EXT_ID:{raw_pmid}" if raw_pmid else f'TITLE:"{title[:120]}"')
                resp = await client.get(
                    "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                    params={"query": q, "resultType": "core", "pageSize": 1, "format": "json"},
                )
                if resp.status_code == 200:
                    hits = resp.json().get("resultList", {}).get("result", []) or []
                    if hits:
                        epmc_hit = hits[0]
            except Exception:
                epmc_hit = None

            # Always enrich via OpenAlex when a DOI is present (verifies books/humanities AND adds citation graph!)
            if raw_doi:
                try:
                    oa_resp = await client.get(f"https://api.openalex.org/works/https://doi.org/{raw_doi}")
                    if oa_resp.status_code == 200:
                        cand = oa_resp.json()
                        if cand.get("id"):
                            oa_hit = cand
                except Exception:
                    oa_hit = None

                if not epmc_hit and not oa_hit:
                    try:
                        cr_resp = await client.get(f"https://api.crossref.org/works/{raw_doi}")
                        if cr_resp.status_code == 200:
                            cr_hit = (cr_resp.json() or {}).get("message")
                    except Exception:
                        cr_hit = None

            authors = list(item.get("authors") or [])
            year = item.get("year")
            venue = str(item.get("venue") or "").strip()
            abstract = str(item.get("key_thesis") or item.get("why_primary") or "").strip()
            citation_count = 0
            pmcid = ""
            openalex_id = ""
            author_countries: list[str] = []
            referenced_work_ids: list[str] = []
            is_oa = False
            oa_url = ""
            url = str(item.get("url") or "").strip()

            if epmc_hit or oa_hit or cr_hit:
                verified_api += 1

            if epmc_hit:
                title = str(epmc_hit.get("title") or title).strip().rstrip(".")
                raw_doi = str(epmc_hit.get("doi") or raw_doi).strip()
                raw_pmid = str(epmc_hit.get("pmid") or raw_pmid).strip()
                pmcid = str(epmc_hit.get("pmcid") or "").strip()
                citation_count = max(citation_count, int(epmc_hit.get("citedByCount") or 0))
                if epmc_hit.get("pubYear"):
                    try:
                        year = int(epmc_hit["pubYear"])
                    except Exception:
                        pass
                if epmc_hit.get("journalInfo", {}).get("journal", {}).get("title"):
                    venue = str(epmc_hit["journalInfo"]["journal"]["title"])
                if epmc_hit.get("abstractText"):
                    abstract = re.sub(r"<[^>]+>", " ", str(epmc_hit["abstractText"]))[:1400].strip()
                al = epmc_hit.get("authorList", {}).get("author", []) or []
                if al:
                    authors = [str(a.get("fullName") or a.get("lastName") or "").strip() for a in al[:6] if a.get("fullName") or a.get("lastName")]

            if oa_hit:
                from backend.sources.openalex import extract_author_countries, short_openalex_id

                openalex_id = short_openalex_id(oa_hit.get("id"))
                citation_count = max(citation_count, int(oa_hit.get("cited_by_count") or 0))
                author_countries = extract_author_countries(oa_hit)
                referenced_work_ids = [
                    short_openalex_id(r) for r in (oa_hit.get("referenced_works") or [])[:45] if short_openalex_id(r)
                ]
                oa_info = oa_hit.get("open_access") or {}
                if oa_info.get("is_oa"):
                    is_oa = True
                    oa_url = str(oa_info.get("oa_url") or "")
                if not epmc_hit:
                    if oa_hit.get("title"):
                        title = str(oa_hit["title"]).strip().rstrip(".")
                    if oa_hit.get("publication_year"):
                        year = int(oa_hit["publication_year"])
                    src_name = ((oa_hit.get("primary_location") or {}).get("source") or {}).get("display_name")
                    if src_name:
                        venue = str(src_name)
                    oa_authors = [
                        str((a.get("author") or {}).get("display_name") or "").strip()
                        for a in (oa_hit.get("authorships") or [])[:6]
                    ]
                    if any(oa_authors):
                        authors = [a for a in oa_authors if a]

            if cr_hit and not epmc_hit and not oa_hit:
                cr_titles = cr_hit.get("title") or []
                if cr_titles and isinstance(cr_titles, list):
                    title = str(cr_titles[0]).strip().rstrip(".")
                citation_count = max(citation_count, int(cr_hit.get("is-referenced-by-count") or 0))
                cr_cont = cr_hit.get("container-title") or []
                if cr_cont and isinstance(cr_cont, list) and not venue:
                    venue = str(cr_cont[0]).strip()
                elif cr_hit.get("publisher") and not venue:
                    venue = str(cr_hit["publisher"]).strip()

            if not url:
                if raw_pmid:
                    url = f"https://pubmed.ncbi.nlm.nih.gov/{raw_pmid}/"
                elif raw_doi:
                    url = f"https://doi.org/{raw_doi}"

            from backend.agents.analysis import canonical_study_design
            from backend.models import DISCIPLINE_LABELS, LEGACY_DISCIPLINE_MAP

            raw_disc = str(item.get("primary_discipline") or "philosophy_of_psychiatry").strip().lower()
            clean_disc = raw_disc if raw_disc in DISCIPLINE_LABELS else LEGACY_DISCIPLINE_MAP.get(raw_disc, "philosophy_of_psychiatry")
            clean_sec = [
                (d if d in DISCIPLINE_LABELS else LEGACY_DISCIPLINE_MAP.get(d, ""))
                for d in (item.get("secondary_disciplines") or [])
            ]
            clean_sec = [d for d in clean_sec if d and d != clean_disc]
            study_hint = str(item.get("study_type_hint") or "review_or_commentary").strip()

            seed_key = raw_doi or raw_pmid or tkey
            pid = f"P-{hashlib.sha256(seed_key.encode('utf-8')).hexdigest()[:10].upper()}"
            rec = PaperRecord(
                id=pid,
                diagnosis_id=slug,
                run_id=f"scout_{slug[:10]}",
                title=title,
                authors=authors[:6],
                year=int(year) if isinstance(year, (int, str)) and str(year).isdigit() else None,
                venue=venue,
                doi=raw_doi,
                pmid=raw_pmid,
                pmcid=pmcid,
                openalex_id=openalex_id,
                url=url,
                open_access_url=(
                    f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/"
                    if pmcid
                    else (oa_url or (url if "philarchive" in url or "plato.stanford" in url else ""))
                ),
                is_open_access=bool(pmcid or is_oa or "philarchive" in url or "plato.stanford" in url),
                citation_count=citation_count,
                primary_discipline=clean_disc,
                secondary_disciplines=clean_sec[:3],
                retrieval_track="external_research_scout",
                study_type_hint=study_hint,
                canonical_design=canonical_study_design(study_hint),
                author_countries=author_countries,
                referenced_work_ids=referenced_work_ids,
                abstract=abstract,
                text_depth="abstract_only" if abstract else "metadata_only",
            )
            added.append(rec)
            seen_titles.add(tkey)
            if raw_doi:
                seen_dois.add(raw_doi.lower())
            if raw_pmid:
                seen_pmids.add(raw_pmid)

    if added:
        merged = existing_papers + added
        score_corpus_relevance(merged, node)
        # Writing updated bibliography automatically marks downstream pages stale in staging
        store.write_bibliography(
            node=node,
            run_id=f"scout_{slug[:10]}",
            papers=merged,
            extractions=existing_exts,
            preliminary=(len(existing_exts) == 0),
            mark_downstream_stale=True,
        )

    return {
        "slug": slug,
        "recommended": len(scout_items),
        "added": len(added),
        "verified_via_api": verified_api,
        "verified_via_epmc": verified_api,
        "skipped_duplicates": skipped_dupes,
        "new_total_papers": len(existing_papers) + len(added),
    }


async def ingest_to_review(db: AtlasDB, store: DossierStore) -> dict[str, Any]:
    """Scan `handoff/to_review/` for dropped external JSONs (`scout`, `extractions`, `hub_draft`, `audit_draft`), validate deterministically in staging (leaving live `data/dossiers/` and SQLite untouched), and advance bundles."""
    _ensure_dirs()
    state = _load_queue_state()
    processed: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []

    # 0. Track A: *.scout.json (External Deep Research Scout primary sources — staged!)
    for f in sorted(TO_REVIEW_DIR.glob("*.scout.json")):
        slug = f.name[: -len(".scout.json")]
        try:
            parsed = strip_json_fences(f.read_text(encoding="utf-8"))
            items = parsed if isinstance(parsed, list) else parsed.get("sources", [])
            staging_store = _get_staging_store(store, slug)
            res = await _verify_and_merge_scout_sources(db, staging_store, slug, items)
            entry = state["items"].setdefault(slug, {"slug": slug})
            entry["review_status"] = "scout_merged_to_review"
            entry["scout"] = {**res, "ingested_at": utc_now_iso()}
            entry["next_action"] = (
                f"Staged {res['added']} curated works under staging/ -> review and approve or proceed to Stage 1"
            )
            processed.append({"stage": "trackA_research_scout", **res})
        except Exception as exc:
            errors.append({"file": f.name, "error": str(exc)})

    # 1. Stage 1: *.extractions.json (staged in data/cache/staging/ with persist_edges=False!)
    for f in sorted(TO_REVIEW_DIR.glob("*.extractions.json")):
        slug = f.name[: -len(".extractions.json")]
        try:
            parsed = strip_json_fences(f.read_text(encoding="utf-8"))
            wdir = slug_work_dir(slug)
            atomic_write_json(wdir / "extractions.json", parsed)
            staging_store = _get_staging_store(store, slug)
            res = await cmd_analyze(
                db,
                staging_store,
                slug,
                persist_edges=False,
                default_model_used="external-handoff",
            )
            syn_bundle = _export_synthesis_bundle(slug)
            entry = state["items"].setdefault(slug, {"slug": slug})
            entry["review_status"] = "to_review_stage1"
            entry["stage1"] = {
                "extractions": res["extractions"],
                "quotes_verified": res["quotes_verified"],
                "quotes_total": res["quotes_total"],
                "quote_pass_rate": res["quote_pass_rate"],
                "validity_index": res["validity_index"],
                "controversy_index": res["controversy_index"],
                "cohesion": res["cohesion"],
                "ingested_at": utc_now_iso(),
            }
            entry["bundle_stage2"] = str(syn_bundle.relative_to(ROOT_DIR))
            entry["next_action"] = (
                f"Review quote pass rate ({round(res['quote_pass_rate'] * 100, 1)}%), then run "
                f"`02_synthesis_bundle.md` -> drop `{slug}.hub_draft.json`"
            )
            processed.append({"slug": slug, "stage": "stage1_extractions", **res, "next_bundle": str(syn_bundle)})
        except Exception as exc:
            errors.append({"file": f.name, "error": str(exc)})

    # 2. Stage 2: *.hub_draft.json (reads staged bibliography & analysis)
    for f in sorted(TO_REVIEW_DIR.glob("*.hub_draft.json")):
        slug = f.name[: -len(".hub_draft.json")]
        try:
            parsed = strip_json_fences(f.read_text(encoding="utf-8"))
            wdir = slug_work_dir(slug)
            atomic_write_json(wdir / "hub_draft.json", parsed)
            staging_store = _get_staging_store(store, slug)
            res = cmd_mech_audit(db, staging_store, slug)
            aud_bundle = _export_audit_bundle(slug)
            entry = state["items"].setdefault(slug, {"slug": slug})
            entry["review_status"] = "to_review_stage2" if res["passed"] else "needs_fix_stage2"
            entry["stage2"] = {
                "passed": res["passed"],
                "invalid_citation_ids": res["invalid_citation_ids"],
                "citations_valid": res["citations_valid"],
                "citations_total": res["citations_total"],
                "quotes_verified": res["quotes_verified"],
                "quotes_total": res["quotes_total"],
                "ingested_at": utc_now_iso(),
            }
            entry["bundle_stage3"] = str(aud_bundle.relative_to(ROOT_DIR))
            entry["next_action"] = (
                f"Run `03_audit_bundle.md` in fresh opposite model -> drop `{slug}.audit_draft.json`"
                if res["passed"]
                else f"FIX invalid citations {res['invalid_citation_ids']} in `{slug}.hub_draft.json` & re-ingest"
            )
            processed.append({"slug": slug, "stage": "stage2_hub", **res, "next_bundle": str(aud_bundle)})
        except Exception as exc:
            errors.append({"file": f.name, "error": str(exc)})

    # 3. Stage 3: *.audit_draft.json (validates against staged dossier; NEVER writes live)
    for f in sorted(TO_REVIEW_DIR.glob("*.audit_draft.json")):
        slug = f.name[: -len(".audit_draft.json")]
        try:
            parsed = strip_json_fences(f.read_text(encoding="utf-8"))
            wdir = slug_work_dir(slug)
            atomic_write_json(wdir / "audit_draft.json", parsed)
            from backend.agents.audit import RawEpistemicAudit, compute_base_scorecard, run_mechanical_audit_core_hub
            from backend.bulk import _parse_hub_draft

            staging_store = _get_staging_store(store, slug)
            bib = staging_store.read_bibliography(slug)
            an = staging_store.read_analysis(slug)
            if not bib or not an:
                raise ValueError(f"Missing staged bibliography/analysis for {slug}.")
            papers, exts, _ = bib
            analysis = an[0]
            hub_data = json.loads((wdir / "hub_draft.json").read_text(encoding="utf-8"))
            hub = _parse_hub_draft(slug, analysis.run_id, analysis, hub_data)
            mech, _ = run_mechanical_audit_core_hub(hub=hub, papers=papers, extractions=exts, analysis=analysis)
            raw_ep = RawEpistemicAudit.model_validate(parsed)
            preview_sc, _ = compute_base_scorecard(
                diagnosis_id=slug,
                run_id=analysis.run_id,
                mech=mech,
                raw_epistemic=raw_ep,
                papers=papers,
                auto_repaired=hub.revision_count > 0,
            )
            unsupported = [sc.model_dump() for sc in raw_ep.claim_spot_checks if sc.verdict in ("unsupported", "overstated")]
            entry = state["items"].setdefault(slug, {"slug": slug})
            entry["review_status"] = "to_review_ready"
            entry["stage3"] = {
                "preview_score": preview_sc.overall_score,
                "preview_grade": preview_sc.grade,
                "disciplinary_balance": raw_ep.disciplinary_balance_score,
                "fringe_fairness": raw_ep.fringe_fairness_score,
                "tier_consistency": raw_ep.tier_consistency_score,
                "spot_checks_count": len(raw_ep.claim_spot_checks),
                "flagged_spot_checks": len(unsupported),
                "ingested_at": utc_now_iso(),
            }
            entry["next_action"] = (
                f"READY FOR REVIEW -> run `python -m backend.handoff review {slug}` then `approve {slug}`"
            )
            processed.append(
                {
                    "slug": slug,
                    "stage": "stage3_audit_preview",
                    "review_status": "to_review_ready",
                    "preview_score": preview_sc.overall_score,
                    "preview_grade": preview_sc.grade,
                    "flagged_spot_checks": unsupported,
                }
            )
        except Exception as exc:
            errors.append({"file": f.name, "error": str(exc)})

    _save_queue_state(state)
    return {"processed": processed, "errors": errors, "review_queue_md": str(QUEUE_MD_PATH)}


def benchmark_review(db: AtlasDB, store: DossierStore, slug: str) -> dict[str, Any]:
    """Compare an external `to_review` handoff against our internal audited baseline across key quality metrics."""
    state = _load_queue_state()
    entry = (state.get("items") or {}).get(slug)
    if not entry:
        raise KeyError(f"'{slug}' is not in the handoff review queue. Run `handoff export/ingest` first.")

    # Compute internal audited baseline across existing committed hubs
    base_scores: list[float] = []
    base_quote_rates: list[float] = []
    base_cite_rates: list[float] = []
    base_bal: list[float] = []
    base_fringe: list[float] = []
    for s in store.list_slugs():
        if s == slug:
            continue
        aud = store.read_audit(s)
        if aud and aud.base:
            sc = aud.base
            base_scores.append(sc.overall_score)
            base_quote_rates.append(sc.mechanical.quote_pass_rate * 100.0)
            base_cite_rates.append(sc.mechanical.citation_pass_rate * 100.0)
            base_bal.append(sc.epistemic.disciplinary_balance_score)
            base_fringe.append(sc.epistemic.fringe_fairness_score)

    def _avg(vals: list[float]) -> float | None:
        return round(statistics.mean(vals), 1) if vals else None

    s1 = entry.get("stage1") or {}
    s2 = entry.get("stage2") or {}
    s3 = entry.get("stage3") or {}
    ext_cite_rate = (
        round((s2["citations_valid"] / s2["citations_total"]) * 100.0, 1)
        if s2 and s2.get("citations_total")
        else None
    )

    return {
        "slug": slug,
        "review_status": entry.get("review_status"),
        "external_run": {
            "audit_score": s3.get("preview_score"),
            "audit_grade": s3.get("preview_grade"),
            "quote_pass_rate_pct": round(s1.get("quote_pass_rate", 0) * 100.0, 1) if s1 else None,
            "citation_pass_rate_pct": ext_cite_rate,
            "disciplinary_balance": s3.get("disciplinary_balance"),
            "fringe_fairness": s3.get("fringe_fairness"),
            "flagged_spot_checks": s3.get("flagged_spot_checks"),
        },
        "internal_baseline_avg": {
            "hubs_sampled": len(base_scores),
            "audit_score": _avg(base_scores),
            "quote_pass_rate_pct": _avg(base_quote_rates),
            "citation_pass_rate_pct": _avg(base_cite_rates),
            "disciplinary_balance": _avg(base_bal),
            "fringe_fairness": _avg(base_fringe),
        },
        "recommendation": (
            "PASS — Ready to commit with `python -m backend.handoff approve " + slug + "`"
            if (s2.get("passed") and (s3.get("preview_score") or 0) >= 82.0 and (s1.get("quote_pass_rate") or 0) >= 0.85)
            else "REVIEW / TUNE PROMPTS — Inspect quote pass rate, invalid citations, or flagged spot-checks before approving."
        ),
    }


def approve_handoff(
    db: AtlasDB,
    store: DossierStore,
    slug: str,
    *,
    force: bool = False,
) -> dict[str, Any]:
    """Promote a reviewed staged handoff dossier into live Storage v2 + SQLite and archive its to_review files."""
    state = _load_queue_state()
    entry = (state.get("items") or {}).get(slug)
    if not entry:
        raise ValueError(f"'{slug}' is not in the handoff review queue. Run `handoff ingest` first.")

    review = benchmark_review(db, store, slug)
    if not force:
        if entry.get("review_status") != "to_review_ready":
            raise ValueError(
                f"Cannot approve '{slug}': review_status is '{entry.get('review_status')}', expected 'to_review_ready'. "
                "Complete Stages 1–3 or pass --force to override."
            )
        if not str(review.get("recommendation", "")).startswith("PASS"):
            raise ValueError(
                f"Cannot approve '{slug}': benchmark review did not pass ({review.get('recommendation')}). "
                "Address the flagged issues or pass --force to override."
            )

    # Promote staged dossier folder atomically over live data/dossiers/<slug>/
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

    # Persist literature-verified comorbidity edges from the promoted analysis into SQLite
    an_res = store.read_analysis(slug)
    if an_res:
        analysis, verified_edges, _, _ = an_res
        edges_to_save = verified_edges or build_verified_edges_from_updates(slug, analysis.comorbidity_updates)
        if edges_to_save:
            db.upsert_edges_bulk(edges_to_save)
            db.recompute_graph_metrics()

    res = cmd_commit(db, store, slug)

    # Clean up staged copy now that live dossier is committed
    if staged_dir.exists():
        shutil.rmtree(staged_dir)

    archive_dir = TO_REVIEW_DIR / "approved"
    archive_dir.mkdir(parents=True, exist_ok=True)
    for suffix in (".scout.json", ".extractions.json", ".hub_draft.json", ".audit_draft.json"):
        src = TO_REVIEW_DIR / f"{slug}{suffix}"
        if src.exists():
            shutil.move(str(src), str(archive_dir / src.name))

    entry["review_status"] = "approved_committed"
    entry["approved_at"] = utc_now_iso()
    entry["next_action"] = f"Committed to `data/dossiers/{slug}/` (Grade {res['audit_grade']} · {res['audit_score']})"
    _save_queue_state(state)
    return res


def main() -> None:
    parser = argparse.ArgumentParser(prog="nosology-handoff", description="External Gemini/Claude Handoff & Review CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    exp = sub.add_parser("export", help="Export Research Scout prompt + relevance-filtered Stage 1 bundle into handoff/outbox/")
    exp.add_argument("slugs", nargs="+", help="Diagnosis slug(s) to export")
    exp.add_argument("--core", type=int, default=32, help="Relevance-filtered primary core paper count (default: 32)")

    sct = sub.add_parser("scout", help="Export Deep Research Scout prompt (00_research_scout_prompt.md) only")
    sct.add_argument("slugs", nargs="+", help="Diagnosis slug(s) to export scout prompt for")

    sub.add_parser("ingest", help="Validate dropped files in handoff/to_review/ in staging and export next-stage bundles")
    sub.add_parser("status", help="Show all items in the external handoff review queue")

    rev = sub.add_parser("review", help="Benchmark an external handoff run against internal Wave 1 baseline")
    rev.add_argument("slug", help="Diagnosis slug")

    app = sub.add_parser("approve", help="Commit a reviewed handoff dossier into Storage v2 + SQLite")
    app.add_argument("slug", help="Diagnosis slug")
    app.add_argument("--force", action="store_true", help="Override review_status / benchmark recommendation gate")

    args = parser.parse_args()
    db = AtlasDB()
    seed_atlas_if_empty(db, include_bundled=False, sync_disk=True)
    store = DossierStore()

    if args.cmd == "export":
        out = [export_extraction_bundle(db, store, s, max_core_papers=args.core) for s in args.slugs]
        print(json.dumps(out, indent=2))
        return

    if args.cmd == "scout":
        out = [export_research_scout_bundle(db, store, s) for s in args.slugs]
        print(json.dumps(out, indent=2))
        return

    if args.cmd == "ingest":
        res = asyncio.run(ingest_to_review(db, store))
        print(json.dumps(res, indent=2))
        return

    if args.cmd == "status":
        print(json.dumps(_load_queue_state(), indent=2))
        return

    if args.cmd == "review":
        print(json.dumps(benchmark_review(db, store, args.slug), indent=2))
        return

    if args.cmd == "approve":
        print(json.dumps(approve_handoff(db, store, args.slug, force=args.force), indent=2))
        return


if __name__ == "__main__":
    main()
