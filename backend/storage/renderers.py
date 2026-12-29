"""Markdown serializers, parsers, and citation index builders for Document-Per-Page storage.

- Prose pages (`main.md`, `novice.md`, `intermediate.md`, `expert.md`) are Markdown-canonical
  with YAML frontmatter and deterministic `{#section_id}` anchors so they read cleanly in GitHub,
  Obsidian, or downloaded `.md` while round-tripping losslessly into Pydantic models.
- Data pages (`bibliography.md`, `analysis.md`) are deterministically auto-rendered from their
  canonical JSON siblings and stamped with `generated_from_sha256`.
"""

from __future__ import annotations

import hashlib
import json
import re
from typing import Any

from backend.models import (
    APPROACH_LABELS,
    AnalysisArtifact,
    ComorbidityEdge,
    CoreHubReport,
    DiagnosisNode,
    DISCIPLINE_LABELS,
    KeyTakeaway,
    PaperExtraction,
    PaperRecord,
    ReaderLevel,
    REPORT_MODULES,
    TierModuleContent,
    TierReport,
    get_discipline_approach,
)

LEGACY_DISCIPLINE_LABELS: dict[str, str] = {
    "neuroscience_genetics": "Neuroscience & Genetics",
    "sociology_anthropology": "Sociology & Anthropology",
    "epidemiology_public_health": "Epidemiology & Public Health",
    "lived_experience_critical": "Lived Experience & Critical Psychiatry",
}


def _discipline_label(key: str) -> str:
    return DISCIPLINE_LABELS.get(key) or LEGACY_DISCIPLINE_LABELS.get(key) or key.replace("_", " ").title()


MODULE_TITLE_MAP = dict(REPORT_MODULES)


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def word_count(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text or ""))


def _yaml_quote(val: Any) -> str:
    if val is None:
        return "null"
    if isinstance(val, bool):
        return "true" if val else "false"
    if isinstance(val, (int, float)):
        return str(val)
    return json.dumps(str(val), ensure_ascii=False)


def _format_frontmatter(meta: dict[str, Any]) -> str:
    lines = ["---"]
    for k, v in meta.items():
        if isinstance(v, (dict, list)):
            lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
        else:
            lines.append(f"{k}: {_yaml_quote(v)}")
    lines.append("---")
    return "\n".join(lines)


def parse_frontmatter(md_text: str) -> tuple[dict[str, Any], str]:
    """Parse simple single-line YAML frontmatter emitted by `_format_frontmatter`."""
    if not md_text.startswith("---\n"):
        return {}, md_text
    end_idx = md_text.find("\n---\n", 4)
    if end_idx == -1:
        return {}, md_text
    fm_block = md_text[4:end_idx]
    body = md_text[end_idx + 5 :]
    meta: dict[str, Any] = {}
    for line in fm_block.splitlines():
        if ":" not in line:
            continue
        key, raw_val = line.split(":", 1)
        key = key.strip()
        val_s = raw_val.strip()
        if not val_s or val_s == "null":
            meta[key] = None
        else:
            try:
                meta[key] = json.loads(val_s)
            except json.JSONDecodeError:
                meta[key] = val_s.strip('"').strip("'")
    return meta, body.strip()


# ---------------------------------------------------------------------------
# (a) Main Diagnosis Page — Executive Hub (`main.md`)
# ---------------------------------------------------------------------------


def render_main_markdown(node: DiagnosisNode, hub: CoreHubReport) -> str:
    fm = _format_frontmatter(
        {
            "doc_type": "main",
            "diagnosis_id": node.id,
            "name": node.name,
            "run_id": hub.run_id,
            "status": node.status.value,
            "cluster": node.cluster.value,
            "prevalence_rank": node.prevalence_rank,
            "prevalence_display": node.prevalence_display,
            "dsm5_code": node.dsm5_code,
            "icd11_code": node.icd11_code,
            "hitop_spectrum": node.hitop_spectrum,
            "validity_index": hub.validity_index,
            "controversy_index": hub.controversy_index,
            "bps_overall": hub.bps_overall.model_dump(),
            "interdisciplinary_cohesion": hub.interdisciplinary_cohesion,
            "model_used": hub.model_used,
            "prompt_version": hub.prompt_version,
            "revision_count": hub.revision_count,
            "generated_at": hub.generated_at,
        }
    )

    lines: list[str] = [
        fm,
        "",
        f"# {node.name} — Executive Overview & Reference Hub",
        "",
        "## Executive Overview {#overview}",
        "",
        hub.overview_md.strip(),
        "",
        "## Key Epistemic & Clinical Takeaways {#key_takeaways}",
        "",
    ]

    for kt in hub.key_takeaways:
        cites = " ".join(f"[{c.strip('[]')}]" for c in kt.citations if c.strip())
        cite_suffix = f" {cites}" if cites and cites not in kt.takeaway else ""
        lines.append(f"### {kt.title} {{#{kt.dimension_id}}}")
        lines.append("")
        lines.append(f"{kt.takeaway.strip()}{cite_suffix}")
        lines.append("")

    if hub.discipline_perspectives:
        lines.append("## Interdisciplinary Interface Snapshot {#interdisciplinary_snapshot}")
        lines.append("")
        lines.append("| Discipline | Primary Framing | Methods | Key Blind Spots |")
        lines.append("|---|---|---|---|")
        for dp in hub.discipline_perspectives:
            label = _discipline_label(dp.discipline)
            lines.append(
                f"| **{label}** | {dp.framing.replace('|', '/')} | "
                f"{dp.primary_methods.replace('|', '/')} | {dp.blind_spots.replace('|', '/')} |"
            )
        lines.append("")

    if hub.theory_comparisons:
        lines.append("## Mainstream vs. Heterodox vs. Fringe Theories {#theories_snapshot}")
        lines.append("")
        lines.append("| Theory / Model | Epistemic Tier | Core Claim | Evidence & Mainstream View |")
        lines.append("|---|---|---|---|")
        for tc in hub.theory_comparisons:
            ev = f"{tc.evidence_status} *Mainstream:* {tc.mainstream_response}".strip()
            lines.append(
                f"| **{tc.theory_name.replace('|', '/')}** | `{tc.tier.value}` | "
                f"{tc.core_claim.replace('|', '/')} | {ev.replace('|', '/')} |"
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def parse_main_markdown(
    md_text: str,
    core_tables: dict[str, Any] | None = None,
) -> CoreHubReport:
    meta, body = parse_frontmatter(md_text)
    tables = core_tables or {}

    # Extract Overview block
    ov_m = re.search(
        r"##\s+Executive Overview\s*\{#overview\}\s*\n([\s\S]*?)(?=\n##\s+|\Z)", body
    )
    overview_md = ov_m.group(1).strip() if ov_m else body[:1500].strip()

    # Extract Key Takeaways
    takeaways: list[KeyTakeaway] = []
    kt_block_m = re.search(
        r"##\s+Key Epistemic & Clinical Takeaways\s*\{#key_takeaways\}\s*\n([\s\S]*?)(?=\n##\s+|\Z)",
        body,
    )
    if kt_block_m:
        for m in re.finditer(
            r"###\s+(.+?)\s*\{#([a-z0-9_]+)\}\s*\n([\s\S]*?)(?=\n###\s+|\Z)",
            kt_block_m.group(1),
        ):
            title = m.group(1).strip()
            dim_id = m.group(2).strip()
            text = m.group(3).strip()
            cites = list(dict.fromkeys(re.findall(r"\[(P-[A-Z0-9]{6,16})\]", text)))
            takeaways.append(
                KeyTakeaway(dimension_id=dim_id, title=title, takeaway=text, citations=cites)
            )

    bps_raw = meta.get("bps_overall") or {"bio": 0.34, "psycho": 0.33, "social": 0.33}
    return CoreHubReport(
        diagnosis_id=str(meta.get("diagnosis_id") or ""),
        run_id=str(meta.get("run_id") or ""),
        overview_md=overview_md,
        key_takeaways=takeaways,
        discipline_perspectives=tables.get("discipline_perspectives") or [],
        theory_comparisons=tables.get("theory_comparisons") or [],
        validity_index=float(meta.get("validity_index") or 50.0),
        controversy_index=float(meta.get("controversy_index") or 50.0),
        bps_overall=bps_raw,
        interdisciplinary_cohesion=float(meta.get("interdisciplinary_cohesion") or 0.0),
        generated_at=str(meta.get("generated_at") or ""),
        model_used=str(meta.get("model_used") or ""),
        prompt_version=str(meta.get("prompt_version") or "hub-v1"),
        revision_count=int(meta.get("revision_count") or 0),
    )


# ---------------------------------------------------------------------------
# (c, d, e) Dedicated Reading-Level Pages (`novice.md`, `intermediate.md`, `expert.md`)
# ---------------------------------------------------------------------------


def render_tier_markdown(node: DiagnosisNode, report: TierReport) -> str:
    tier_label = report.tier.value.capitalize()
    fm = _format_frontmatter(
        {
            "doc_type": report.tier.value,
            "diagnosis_id": node.id,
            "name": node.name,
            "run_id": report.run_id,
            "tier": report.tier.value,
            "based_on_main_sha256": report.based_on_main_sha256,
            "model_used": report.model_used,
            "prompt_version": report.prompt_version,
            "revision_count": report.revision_count,
            "generated_at": report.generated_at,
        }
    )

    lines: list[str] = [
        fm,
        "",
        f"# {node.name} — {tier_label} Edition",
        "",
        "## Executive Synthesis {#executive_summary}",
        "",
        report.executive_summary_md.strip(),
        "",
    ]

    for idx, mod in enumerate(report.modules, start=1):
        lines.append(f"## {idx}. {mod.title} {{#{mod.module_id}}}")
        lines.append("")
        if mod.summary_takeaway.strip():
            lines.append(f"> **Key Takeaway:** {mod.summary_takeaway.strip()}")
            lines.append("")
        lines.append(mod.body_md.strip())
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def parse_tier_markdown(md_text: str) -> TierReport:
    meta, body = parse_frontmatter(md_text)
    tier_val = str(meta.get("tier") or meta.get("doc_type") or "intermediate")

    exec_m = re.search(
        r"##\s+Executive Synthesis\s*\{#executive_summary\}\s*\n([\s\S]*?)(?=\n##\s+|\Z)", body
    )
    exec_md = exec_m.group(1).strip() if exec_m else ""

    modules: list[TierModuleContent] = []
    for m in re.finditer(
        r"##\s+(?:\d+\.\s+)?(.+?)\s*\{#([a-z0-9_]+)\}\s*\n([\s\S]*?)(?=\n##\s+|\Z)", body
    ):
        title = m.group(1).strip()
        mod_id = m.group(2).strip()
        if mod_id == "executive_summary":
            continue
        chunk = m.group(3).strip()
        takeaway = ""
        tk_m = re.match(r"^>\s*\*\*Key Takeaway:\*\*\s*(.+?)\n\n([\s\S]*)$", chunk)
        if tk_m:
            takeaway = tk_m.group(1).strip()
            body_md = tk_m.group(2).strip()
        else:
            body_md = chunk
        cites = list(dict.fromkeys(re.findall(r"\[(P-[A-Z0-9]{6,16})\]", body_md)))
        modules.append(
            TierModuleContent(
                module_id=mod_id,
                title=MODULE_TITLE_MAP.get(mod_id, title),
                summary_takeaway=takeaway,
                body_md=body_md,
                key_citations=cites,
            )
        )

    return TierReport(
        diagnosis_id=str(meta.get("diagnosis_id") or ""),
        run_id=str(meta.get("run_id") or ""),
        tier=ReaderLevel(tier_val),
        executive_summary_md=exec_md,
        modules=modules,
        based_on_main_sha256=str(meta.get("based_on_main_sha256") or ""),
        generated_at=str(meta.get("generated_at") or ""),
        model_used=str(meta.get("model_used") or ""),
        prompt_version=str(meta.get("prompt_version") or "tier-v1"),
        revision_count=int(meta.get("revision_count") or 0),
    )


# ---------------------------------------------------------------------------
# (b) Standalone Bibliography / Sources Document (`bibliography.md`)
# ---------------------------------------------------------------------------


def render_bibliography_markdown(
    node: DiagnosisNode,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    generated_from_sha256: str,
) -> str:
    ext_map = {e.paper_id: e for e in extractions}
    fm = _format_frontmatter(
        {
            "doc_type": "bibliography",
            "diagnosis_id": node.id,
            "name": node.name,
            "paper_count": len(papers),
            "extracted_count": len(extractions),
            "full_text_count": sum(1 for p in papers if p.text_depth == "full_text"),
            "generated_from_sha256": generated_from_sha256,
        }
    )

    lines: list[str] = [
        fm,
        "",
        f"# {node.name} — Verified Bibliography & Source Catalog",
        "",
        f"Total verified works: **{len(papers)}** · Extracted: **{len(extractions)}** · "
        f"Open-access full texts: **{sum(1 for p in papers if p.text_depth == 'full_text')}**",
        "",
    ]

    grouped: dict[str, list[PaperRecord]] = {}
    for p in sorted(papers, key=lambda x: (-x.citation_count, -(x.year or 0), x.id)):
        grouped.setdefault(p.primary_discipline, []).append(p)

    for disc_key, label in DISCIPLINE_LABELS.items():
        items = grouped.get(disc_key) or []
        if not items:
            continue
        extracted_items = [p for p in items if p.id in ext_map]
        scanned_items = [p for p in items if p.id not in ext_map]
        lines.append(f"## {label} ({len(items)}) {{#{disc_key}}}")
        lines.append("")
        for p in extracted_items:
            ext = ext_map[p.id]
            authors = ", ".join(p.authors[:4]) + (" et al." if len(p.authors) > 4 else "")
            yr = p.year or "n.d."
            link = f" — [Source]({p.url})" if p.url else ""
            doi_s = f" · DOI: `{p.doi}`" if p.doi else ""
            depth_s = "OA Full Text" if p.text_depth == "full_text" else "Abstract"
            lines.append(f"### `{p.id}` {p.title}")
            lines.append(
                f"*{authors or 'Unknown authors'}* ({yr}). **{p.venue or 'Scholarly source'}**. "
                f"{depth_s} · {p.citation_count} citations{doi_s}{link}"
            )
            lines.append(
                f"- **Design:** `{ext.study_design}` · **Epistemic Tier:** `{ext.epistemic_tier.value}` · "
                f"**BPS:** {round(ext.bps_bio * 100)}% Bio / {round(ext.bps_psycho * 100)}% Psy / {round(ext.bps_social * 100)}% Soc"
            )
            for f in ext.key_findings[:3]:
                lines.append(f"- *{f.dimension.replace('_', ' ')}:* {f.claim}")
            for q in ext.verbatim_excerpts:
                if q.verified:
                    lines.append(f'> “{q.quote}” *(verified verbatim)*')
            lines.append("")
        if scanned_items:
            if extracted_items:
                lines.append(f"### Additional Surveyed Works ({len(scanned_items)})")
                lines.append("")
            for p in scanned_items:
                authors = ", ".join(p.authors[:3]) + (" et al." if len(p.authors) > 3 else "")
                yr = p.year or "n.d."
                link = f" ([Source]({p.url}))" if p.url else ""
                doi_s = f" · `{p.doi}`" if p.doi else ""
                lines.append(
                    f"- **`{p.id}`** {authors or 'Unknown'} ({yr}). *{p.title}*. "
                    f"{p.venue or 'Scholarly source'} · {p.citation_count} cites{doi_s}{link}"
                )
            lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def build_citations_index(
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
) -> dict[str, dict[str, Any]]:
    """Compact per-paper lookup so prose pages can preview [P-...] citations without loading bibliography.json."""
    ext_map = {e.paper_id: e for e in extractions}
    index: dict[str, dict[str, Any]] = {}
    for p in papers:
        ext = ext_map.get(p.id)
        verified_quotes = [q.quote for q in ext.verbatim_excerpts if q.verified][:2] if ext else []
        index[p.id] = {
            "id": p.id,
            "title": p.title,
            "authors": p.authors[:4],
            "year": p.year,
            "venue": p.venue,
            "doi": p.doi,
            "pmid": p.pmid,
            "pmcid": p.pmcid,
            "url": p.url,
            "open_access_url": p.open_access_url,
            "primary_discipline": p.primary_discipline,
            "approach": get_discipline_approach(p.primary_discipline),
            "text_depth": p.text_depth,
            "citation_count": p.citation_count,
            "epistemic_tier": ext.epistemic_tier.value if ext else None,
            "study_design": ext.study_design if ext else p.study_type_hint,
            "canonical_design": p.canonical_design or "",
            "quotes": verified_quotes,
            "abstract_snippet": (p.abstract[:280] + "…") if len(p.abstract) > 280 else p.abstract,
        }
    return index


# ---------------------------------------------------------------------------
# (f) Standalone Data Analysis Document (`analysis.md`)
# ---------------------------------------------------------------------------


def render_analysis_markdown(
    node: DiagnosisNode,
    analysis: AnalysisArtifact,
    edges: list[ComorbidityEdge],
    diag_names: dict[str, str],
    generated_from_sha256: str,
) -> str:
    cs = analysis.corpus_stats
    cm = analysis.citation_matrix
    wa = analysis.weird_analysis
    rd = analysis.research_depth
    fm = _format_frontmatter(
        {
            "doc_type": "analysis",
            "diagnosis_id": node.id,
            "name": node.name,
            "run_id": analysis.run_id,
            "validity_index": analysis.validity_index,
            "controversy_index": analysis.controversy_index,
            "cross_discipline_index": cm.cross_discipline_index,
            "approach_cohesion_index": analysis.approach_matrix.cross_discipline_index if analysis.approach_matrix else None,
            "research_depth_score": rd.score if rd else None,
            "research_depth_tier": rd.tier if rd else "",
            "weird_pct": wa.get("weird_pct", 0.0),
            "generated_from_sha256": generated_from_sha256,
            "computed_at": analysis.computed_at,
        }
    )

    val_str = f"{analysis.validity_index:.1f} / 100" if analysis.validity_index is not None else "Not yet extracted"
    cont_str = (
        f"{analysis.controversy_index:.1f} / 100"
        if analysis.controversy_index is not None
        else "Not yet extracted"
    )
    lines: list[str] = [
        fm,
        "",
        f"# {node.name} — Quantitative Data Analysis & Bibliometrics",
        "",
        "## Corpus Overview",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Total Cataloged Works | {cs.get('total_papers', 0)} |",
        f"| Deeply Extracted Works | {cs.get('extracted_papers', 0)} |",
        f"| Open-Access Full Text | {cs.get('full_text_count', 0)} ({cs.get('full_text_pct', 0)}%) |",
        f"| Median Empirical Sample N | {cs.get('median_sample_size') or 'N/A'} |",
        f"| Research Depth Score | {f'{rd.score:.1f} / 100 ({rd.tier})' if rd else 'N/A'} |",
        f"| Corpus Validity Index | {val_str} |",
        f"| Corpus Controversy Index | {cont_str} |",
        f"| Interdisciplinary Cohesion (17 Disciplines) | {cm.cross_discipline_index:.1f} / 100 ({cm.resolved_reference_edges} resolved links) |",
        (
            f"| Cross-Approach Cohesion (4 Epistemic Approaches) | {analysis.approach_matrix.cross_discipline_index:.1f} / 100 |"
            if analysis.approach_matrix is not None
            else "| Cross-Approach Cohesion (4 Epistemic Approaches) | N/A |"
        ),
        f"| BPS Framing Divergence | {cs.get('bps_framing_divergence', 0.0)} / 100 |",
        f"| WEIRD Institutional Share | {wa.get('weird_pct', 0.0)}% WEIRD / {wa.get('non_weird_pct', 0.0)}% Non-WEIRD |",
        "",
    ]

    if analysis.bps_by_approach:
        lines.extend(
            [
                "## Biopsychosocial Framing by Broad Epistemic Approach",
                "",
                "| Broad Approach | Biological | Psychological | Social / Structural |",
                "|---|---:|---:|---:|",
            ]
        )
        for app_key, bps in analysis.bps_by_approach.items():
            lines.append(
                f"| {APPROACH_LABELS.get(app_key, app_key)} | {round(bps.bio * 100)}% | {round(bps.psycho * 100)}% | {round(bps.social * 100)}% |"
            )
        lines.append("")

    lines.extend(
        [
            "## Biopsychosocial Framing by Granular Discipline",
            "",
            "| Discipline | Biological | Psychological | Social / Structural |",
            "|---|---:|---:|---:|",
            (
                f"| **Overall Corpus** | {round(analysis.bps_overall.bio * 100)}% | {round(analysis.bps_overall.psycho * 100)}% | {round(analysis.bps_overall.social * 100)}% |"
                if analysis.bps_overall is not None
                else "| **Overall Corpus** | — | — | — |"
            ),
        ]
    )
    for disc, bps in analysis.bps_by_discipline.items():
        lines.append(
            f"| {_discipline_label(disc)} | {round(bps.bio * 100)}% | {round(bps.psycho * 100)}% | {round(bps.social * 100)}% |"
        )

    if analysis.publication_timeline:
        lines.extend(["", "## Multi-Decade Research Trajectory", "", "| Decade | Indexed Works |", "|---|---:|"])
        for pt in analysis.publication_timeline:
            lines.append(f"| {pt.decade} | {pt.total:,} |")

    if analysis.evidence_pyramid:
        lines.extend(["", "## Study Design / Evidence Mix", "", "| Study Design | Papers |", "|---|---:|"])
        for k, v in sorted(analysis.evidence_pyramid.items(), key=lambda kv: -kv[1]):
            lines.append(f"| {k.replace('_', ' ').title()} | {v} |")

    if edges:
        lines.extend(
            [
                "",
                "## Linked Comorbidities & Nosology Edges",
                "",
                "| Linked Condition | Relationship | Odds Ratio / Overlap | Source |",
                "|---|---|---|---|",
            ]
        )
        for e in edges[:20]:
            other_id = e.target_id if e.source_id == node.id else e.source_id
            other_name = diag_names.get(other_id, other_id)
            metric = (
                f"OR {e.odds_ratio}"
                if e.odds_ratio is not None
                else (f"{e.co_occurrence_pct}%" if e.co_occurrence_pct is not None else f"{round(e.likelihood_score * 100)}%")
            )
            lines.append(f"| {other_name} | `{e.relationship_type.value}` | {metric} | `{e.evidence_source}` |")

    return "\n".join(lines).rstrip() + "\n"
