"""Dual-canonical versioned per-diagnosis document store (`data/dossiers/<slug>/`).

Each diagnosis folder stores separate, atomic documents:
- `manifest.json`      — page registry, SHA-256 hashes, summary metrics, tier statuses
- `main.md`            — (a) Main Diagnosis Page (Executive Overview & Reference Hub)
- `core_tables.json`   — structured Module 5 discipline perspectives + Module 6 theory table
- `bibliography.json`  — canonical PaperRecord[] + PaperExtraction[]
- `bibliography.md`    — (b) auto-rendered standalone Bibliography document
- `analysis.json`      — canonical AnalysisArtifact + verified ComorbidityEdge[]
- `analysis.md`        — (f) auto-rendered standalone Data Analysis document
- `audit.json`         — ScopedAuditRecord (`base` + per-tier scorecards)
- `novice.md`          — (c) on-demand Novice Explanation Page
- `intermediate.md`    — (d) on-demand Intermediate Explanation Page
- `expert.md`          — (e) on-demand Expert Explanation Page
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from backend.config import settings
from backend.models import (
    AnalysisArtifact,
    AuditScorecard,
    ComorbidityEdge,
    CoreHubReport,
    DiagnosisNode,
    DocumentEntry,
    DossierManifest,
    PaperExtraction,
    PaperRecord,
    ReaderLevel,
    ScopedAuditRecord,
    TierReport,
    utc_now_iso,
)
from backend.storage.renderers import (
    build_citations_index,
    parse_main_markdown,
    parse_tier_markdown,
    render_analysis_markdown,
    render_bibliography_markdown,
    render_main_markdown,
    render_tier_markdown,
    sha256_text,
    word_count,
)


def atomic_write_text(path: Path, text: str) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)
    return sha256_text(text)


def atomic_write_json(path: Path, payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=False, indent=2)
    return atomic_write_text(path, serialized)


class DossierStore:
    """Manages versioned per-diagnosis folders under `data/dossiers/<slug>/`."""

    def __init__(self, root_dir: Path | None = None) -> None:
        self.root_dir = Path(root_dir or (settings.data_dir / "dossiers"))
        self.root_dir.mkdir(parents=True, exist_ok=True)

    def diag_dir(self, diagnosis_id: str) -> Path:
        return self.root_dir / diagnosis_id

    def list_slugs(self) -> list[str]:
        if not self.root_dir.exists():
            return []
        return sorted(
            p.name
            for p in self.root_dir.iterdir()
            if p.is_dir() and (p / "manifest.json").exists()
        )

    def read_manifest(self, diagnosis_id: str) -> DossierManifest | None:
        mf = self.diag_dir(diagnosis_id) / "manifest.json"
        if not mf.exists():
            return None
        return DossierManifest.model_validate_json(mf.read_text(encoding="utf-8"))

    def _get_or_create_manifest(self, diagnosis_id: str) -> DossierManifest:
        existing = self.read_manifest(diagnosis_id)
        if existing:
            return existing
        return DossierManifest(
            diagnosis_id=diagnosis_id,
            documents={
                dt: DocumentEntry(doc_type=dt, status="not_generated")  # type: ignore[arg-type]
                for dt in ("main", "bibliography", "analysis", "novice", "intermediate", "expert", "audit")
            },
        )

    def _save_manifest(self, manifest: DossierManifest) -> DossierManifest:
        manifest.updated_at = utc_now_iso()
        # Derive research_level cleanly from document statuses (stale hubs/tiers remain browsable!)
        docs = manifest.documents
        has_tiers = any(
            docs.get(t) and docs[t].status in ("ready", "stale")
            for t in ("novice", "intermediate", "expert")
        )
        main_ready = bool(docs.get("main") and docs["main"].status in ("ready", "stale"))
        bib_present = bool(docs.get("bibliography") and docs["bibliography"].status in ("ready", "preliminary", "stale"))
        if main_ready and has_tiers:
            manifest.research_level = "complete_with_tiers"
        elif main_ready:
            manifest.research_level = "core_hub"
        elif bib_present:
            manifest.research_level = "preliminary"
        else:
            manifest.research_level = "unresearched"

        # Compute deterministic manifest SHA-256 excluding manifest_sha256 & updated_at
        canonical = manifest.model_dump()
        canonical.pop("manifest_sha256", None)
        canonical.pop("updated_at", None)
        manifest.manifest_sha256 = sha256_text(json.dumps(canonical, sort_keys=True, ensure_ascii=False))
        atomic_write_json(self.diag_dir(manifest.diagnosis_id) / "manifest.json", manifest.model_dump())
        return manifest

    # ------------------------------------------------------------------
    # Write operations
    # ------------------------------------------------------------------

    def write_bibliography(
        self,
        *,
        node: DiagnosisNode,
        run_id: str,
        papers: list[PaperRecord],
        extractions: list[PaperExtraction],
        preliminary: bool = False,
        mark_downstream_stale: bool = True,
    ) -> DossierManifest:
        # Strip machine-local cached_text_path before persisting to git-tracked JSON
        clean_papers = [p.model_copy(update={"cached_text_path": ""}) for p in papers]
        payload = {
            "diagnosis_id": node.id,
            "run_id": run_id,
            "papers": [p.model_dump() for p in clean_papers],
            "extractions": [e.model_dump() for e in extractions],
        }
        ddir = self.diag_dir(node.id)
        json_sha = atomic_write_json(ddir / "bibliography.json", payload)
        md_text = render_bibliography_markdown(node, clean_papers, extractions, json_sha)
        atomic_write_text(ddir / "bibliography.md", md_text)

        manifest = self._get_or_create_manifest(node.id)
        prev_bib_entry = manifest.documents.get("bibliography")
        prev_bib_sha = prev_bib_entry.sha256 if prev_bib_entry else ""
        prev_count = manifest.paper_count

        if run_id:
            manifest.run_id = run_id
        manifest.paper_count = len(clean_papers)
        manifest.extracted_count = len(extractions)
        manifest.full_text_count = sum(1 for p in clean_papers if p.text_depth == "full_text")
        manifest.documents["bibliography"] = DocumentEntry(
            doc_type="bibliography",
            status="preliminary" if preliminary else "ready",
            file="bibliography.md",
            sha256=json_sha,
            word_count=word_count(md_text),
            generated_at=utc_now_iso(),
            source_bib_sha256=json_sha,
            source_bib_paper_count=len(clean_papers),
        )

        # Cascade stale signal to all downstream generated documents when bibliography content changes
        if mark_downstream_stale and prev_bib_sha and prev_bib_sha != json_sha:
            reason = (
                f"Bibliography updated ({prev_count} → {len(clean_papers)} works)"
                if prev_count != len(clean_papers)
                else "Bibliography sources or relevance scores updated"
            )
            for dt in ("analysis", "main", "novice", "intermediate", "expert", "audit"):
                entry = manifest.documents.get(dt)
                if entry and entry.status == "ready" and entry.source_bib_sha256 != json_sha:
                    entry.status = "stale"
                    if not entry.stale_reason:
                        entry.stale_reason = reason
        return self._save_manifest(manifest)

    def write_node_metadata(self, node: DiagnosisNode) -> str:
        """Persist DiagnosisNode definition in the dossier folder so custom conditions survive DB rebuilds."""
        return atomic_write_json(self.diag_dir(node.id) / "node.json", node.model_dump())

    def read_node_metadata(self, diagnosis_id: str) -> DiagnosisNode | None:
        nf = self.diag_dir(diagnosis_id) / "node.json"
        if not nf.exists():
            return None
        return DiagnosisNode.model_validate_json(nf.read_text(encoding="utf-8"))

    def write_analysis(
        self,
        *,
        node: DiagnosisNode,
        analysis: AnalysisArtifact,
        edges: list[ComorbidityEdge],
        diag_names: dict[str, str],
        preliminary: bool = False,
        mark_main_stale: bool = True,
    ) -> DossierManifest:
        verified_edges = [e for e in edges if e.evidence_source == "literature_verified"]
        payload = {
            "diagnosis_id": node.id,
            "run_id": analysis.run_id,
            "preliminary": preliminary,
            "analysis": analysis.model_dump(),
            "verified_edges": [e.model_dump() for e in verified_edges],
        }
        ddir = self.diag_dir(node.id)
        json_sha = atomic_write_json(ddir / "analysis.json", payload)
        md_text = render_analysis_markdown(node, analysis, edges, diag_names, json_sha)
        atomic_write_text(ddir / "analysis.md", md_text)

        manifest = self._get_or_create_manifest(node.id)
        prev_an_entry = manifest.documents.get("analysis")
        prev_an_sha = prev_an_entry.sha256 if prev_an_entry else ""
        bib_entry = manifest.documents.get("bibliography")
        bib_sha = bib_entry.sha256 if bib_entry else ""
        if analysis.run_id:
            manifest.run_id = analysis.run_id
        manifest.validity_index = analysis.validity_index
        manifest.controversy_index = analysis.controversy_index
        manifest.bps_overall = analysis.bps_overall
        manifest.interdisciplinary_cohesion = analysis.citation_matrix.cross_discipline_index
        if analysis.weird_analysis:
            manifest.weird_pct = analysis.weird_analysis.get("weird_pct")
        if analysis.research_depth is not None:
            manifest.research_depth_score = analysis.research_depth.score
            manifest.research_depth_tier = analysis.research_depth.tier
        manifest.documents["analysis"] = DocumentEntry(
            doc_type="analysis",
            status="preliminary" if preliminary else "ready",
            file="analysis.md",
            sha256=json_sha,
            word_count=word_count(md_text),
            generated_at=analysis.computed_at,
            source_bib_sha256=bib_sha,
            source_bib_paper_count=manifest.paper_count or None,
            stale_reason="",
        )
        if mark_main_stale and prev_an_sha and prev_an_sha != json_sha:
            main_entry = manifest.documents.get("main")
            if main_entry and main_entry.status == "ready" and main_entry.source_analysis_sha256 != json_sha:
                main_entry.status = "stale"
                if not main_entry.stale_reason:
                    main_entry.stale_reason = "Bibliometric analysis statistics updated"
        return self._save_manifest(manifest)

    def write_core_hub(
        self,
        *,
        node: DiagnosisNode,
        hub: CoreHubReport,
        mark_existing_tiers_stale: bool = True,
    ) -> tuple[DossierManifest, str]:
        ddir = self.diag_dir(node.id)
        md_text = render_main_markdown(node, hub)
        md_sha = atomic_write_text(ddir / "main.md", md_text)
        tables_payload = {
            "diagnosis_id": node.id,
            "run_id": hub.run_id,
            "discipline_perspectives": [p.model_dump() for p in hub.discipline_perspectives],
            "theory_comparisons": [t.model_dump() for t in hub.theory_comparisons],
        }
        atomic_write_json(ddir / "core_tables.json", tables_payload)

        manifest = self._get_or_create_manifest(node.id)
        bib_entry = manifest.documents.get("bibliography")
        bib_sha = bib_entry.sha256 if bib_entry else ""
        an_entry = manifest.documents.get("analysis")
        an_sha = an_entry.sha256 if an_entry else ""
        manifest.run_id = hub.run_id
        manifest.validity_index = hub.validity_index
        manifest.controversy_index = hub.controversy_index
        manifest.bps_overall = hub.bps_overall
        manifest.interdisciplinary_cohesion = hub.interdisciplinary_cohesion
        prev_main_sha = manifest.documents.get("main").sha256 if manifest.documents.get("main") else ""
        manifest.documents["main"] = DocumentEntry(
            doc_type="main",
            status="ready",
            file="main.md",
            sha256=md_sha,
            word_count=word_count(md_text),
            generated_at=hub.generated_at,
            source_bib_sha256=bib_sha,
            source_bib_paper_count=manifest.paper_count or None,
            source_analysis_sha256=an_sha,
            stale_reason="",
        )
        if mark_existing_tiers_stale and prev_main_sha and prev_main_sha != md_sha:
            for t in ("novice", "intermediate", "expert"):
                entry = manifest.documents.get(t)
                if entry and entry.status == "ready":
                    entry.status = "stale"
                    entry.stale_reason = "Main Executive Hub was updated"
        return self._save_manifest(manifest), md_sha

    def write_tier(
        self,
        *,
        node: DiagnosisNode,
        tier_report: TierReport,
    ) -> tuple[DossierManifest, str]:
        ddir = self.diag_dir(node.id)
        tier_key = tier_report.tier.value
        md_text = render_tier_markdown(node, tier_report)
        md_sha = atomic_write_text(ddir / f"{tier_key}.md", md_text)

        manifest = self._get_or_create_manifest(node.id)
        bib_entry = manifest.documents.get("bibliography")
        main_entry = manifest.documents.get("main")
        manifest.documents[tier_key] = DocumentEntry(
            doc_type=tier_key,  # type: ignore[arg-type]
            status="ready",
            file=f"{tier_key}.md",
            sha256=md_sha,
            word_count=word_count(md_text),
            generated_at=tier_report.generated_at,
            source_bib_sha256=bib_entry.sha256 if bib_entry else "",
            source_bib_paper_count=manifest.paper_count or None,
            source_main_sha256=tier_report.based_on_main_sha256 or (main_entry.sha256 if main_entry else ""),
            stale_reason="",
        )
        return self._save_manifest(manifest), md_sha

    def write_audit(
        self,
        *,
        diagnosis_id: str,
        scope: str,  # "base" | "novice" | "intermediate" | "expert"
        scorecard: AuditScorecard,
    ) -> DossierManifest:
        ddir = self.diag_dir(diagnosis_id)
        existing = self.read_audit(diagnosis_id) or ScopedAuditRecord(diagnosis_id=diagnosis_id)
        if scope == "base":
            existing.base = scorecard
        else:
            existing.tiers[scope] = scorecard
        sha = atomic_write_json(ddir / "audit.json", existing.model_dump())

        manifest = self._get_or_create_manifest(diagnosis_id)
        bib_entry = manifest.documents.get("bibliography")
        main_entry = manifest.documents.get("main")
        if scope == "base":
            manifest.audit_score = scorecard.overall_score
            manifest.audit_grade = scorecard.grade
            if manifest.documents.get("main"):
                manifest.documents["main"].audit_score = scorecard.overall_score
                manifest.documents["main"].audit_grade = scorecard.grade
            # Refresh Research Depth Score in analysis.json to credit the +5.0 independent audit bonus
            an_res = self.read_analysis(diagnosis_id)
            if an_res:
                from backend.agents.analysis import compute_research_depth

                analysis, verified_edges, _an_md, prelim = an_res
                cs = analysis.corpus_stats
                rd = compute_research_depth(
                    papers_scanned=int(cs.get("total_papers") or manifest.paper_count),
                    papers_deep_extracted=int(cs.get("extracted_papers") or manifest.extracted_count),
                    full_text_count=int(cs.get("full_text_count") or manifest.full_text_count),
                    discipline_counts=analysis.discipline_counts,
                    resolved_reference_edges=analysis.citation_matrix.resolved_reference_edges,
                    has_global_timeline=len(analysis.publication_timeline) >= 4,
                    is_audited=True,
                )
                analysis = analysis.model_copy(update={"research_depth": rd})
                payload = {
                    "diagnosis_id": diagnosis_id,
                    "run_id": analysis.run_id,
                    "preliminary": prelim,
                    "analysis": analysis.model_dump(),
                    "verified_edges": [e.model_dump() for e in verified_edges],
                }
                an_sha = atomic_write_json(ddir / "analysis.json", payload)
                if manifest.documents.get("analysis"):
                    manifest.documents["analysis"].sha256 = an_sha
                manifest.research_depth_score = rd.score
                manifest.research_depth_tier = rd.tier
        elif scope in manifest.documents:
            manifest.documents[scope].audit_score = scorecard.overall_score
            manifest.documents[scope].audit_grade = scorecard.grade
        manifest.documents["audit"] = DocumentEntry(
            doc_type="audit",
            status="ready",
            file="audit.json",
            sha256=sha,
            generated_at=scorecard.audited_at,
            audit_score=existing.base.overall_score if existing.base else scorecard.overall_score,
            audit_grade=existing.base.grade if existing.base else scorecard.grade,
            source_bib_sha256=bib_entry.sha256 if bib_entry else "",
            source_bib_paper_count=manifest.paper_count or None,
            source_main_sha256=main_entry.sha256 if main_entry else "",
            stale_reason="",
        )
        return self._save_manifest(manifest)

    # ------------------------------------------------------------------
    # Read operations
    # ------------------------------------------------------------------

    def read_bibliography(self, diagnosis_id: str) -> tuple[list[PaperRecord], list[PaperExtraction], str] | None:
        ddir = self.diag_dir(diagnosis_id)
        jf = ddir / "bibliography.json"
        if not jf.exists():
            return None
        data = json.loads(jf.read_text(encoding="utf-8"))
        papers = [PaperRecord.model_validate(p) for p in data.get("papers", [])]
        exts = [PaperExtraction.model_validate(e) for e in data.get("extractions", [])]
        md_file = ddir / "bibliography.md"
        md_text = md_file.read_text(encoding="utf-8") if md_file.exists() else ""
        return papers, exts, md_text

    def read_citations_index(self, diagnosis_id: str) -> dict[str, dict[str, Any]]:
        bib = self.read_bibliography(diagnosis_id)
        if not bib:
            return {}
        return build_citations_index(bib[0], bib[1])

    def read_analysis(self, diagnosis_id: str) -> tuple[AnalysisArtifact, list[ComorbidityEdge], str, bool] | None:
        ddir = self.diag_dir(diagnosis_id)
        jf = ddir / "analysis.json"
        if not jf.exists():
            return None
        data = json.loads(jf.read_text(encoding="utf-8"))
        analysis = AnalysisArtifact.model_validate(data["analysis"])
        edges = [ComorbidityEdge.model_validate(e) for e in data.get("verified_edges", [])]
        md_file = ddir / "analysis.md"
        md_text = md_file.read_text(encoding="utf-8") if md_file.exists() else ""
        return analysis, edges, md_text, bool(data.get("preliminary", False))

    def read_core_hub(self, diagnosis_id: str) -> tuple[CoreHubReport, str] | None:
        ddir = self.diag_dir(diagnosis_id)
        mf = ddir / "main.md"
        if not mf.exists():
            return None
        md_text = mf.read_text(encoding="utf-8")
        tf = ddir / "core_tables.json"
        tables = json.loads(tf.read_text(encoding="utf-8")) if tf.exists() else {}
        return parse_main_markdown(md_text, tables), md_text

    def read_tier(self, diagnosis_id: str, tier: str) -> tuple[TierReport, str] | None:
        ddir = self.diag_dir(diagnosis_id)
        tf = ddir / f"{tier}.md"
        if not tf.exists():
            return None
        md_text = tf.read_text(encoding="utf-8")
        return parse_tier_markdown(md_text), md_text

    def read_audit(self, diagnosis_id: str) -> ScopedAuditRecord | None:
        af = self.diag_dir(diagnosis_id) / "audit.json"
        if not af.exists():
            return None
        return ScopedAuditRecord.model_validate_json(af.read_text(encoding="utf-8"))
