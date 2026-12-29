"""Async 6-agent pipeline orchestrator with SSE event broadcasting, Storage v2 persistence, and on-demand tier jobs."""

from __future__ import annotations

import asyncio
import json
import re
import uuid
from collections import defaultdict
from typing import Any, AsyncIterator

from backend.agents.analysis import compute_bibliometric_analysis
from backend.agents.audit import (
    audit_core_hub,
    audit_diagnosis_report,
    audit_tier_report,
)
from backend.agents.discovery import discover_literature
from backend.agents.extraction import extract_corpus
from backend.agents.synthesis import (
    repair_core_hub,
    repair_report_modules,
    repair_tier_report,
    synthesize_core_hub,
    synthesize_diagnosis_report,
    synthesize_tier_report,
)
from backend.config import settings
from backend.db import AtlasDB
from backend.llm.gateway import CostTracker, LLMGateway
from backend.models import (
    CoreHubReport,
    DiagnosisNode,
    KeyTakeaway,
    ReaderLevel,
    ResearchDepth,
    ResearchRun,
    TierModuleContent,
    TierReport,
    utc_now_iso,
)
from backend.sources.openalex import OpenAlexClient
from backend.sources.pubmed import EuropePMCClient
from backend.storage.dossier_store import DossierStore


STAGES = ["discovery", "extraction", "analysis", "synthesis", "audit"]
TIER_STAGES = ["synthesis", "audit"]


class PipelineOrchestrator:
    """Runs core research pipelines and on-demand tier generation jobs with SSE progress streaming."""

    def __init__(
        self,
        db: AtlasDB,
        llm: LLMGateway | None = None,
        store: DossierStore | None = None,
    ) -> None:
        self.db = db
        self.llm = llm or LLMGateway()
        if store is not None:
            self.store = store
        elif db.db_path.resolve() != settings.db_path.resolve():
            # Keep isolated test DBs writing to their own temp dossier folder rather than real data/dossiers
            self.store = DossierStore(root_dir=db.db_path.parent / "dossiers")
        else:
            self.store = DossierStore()
        self._subscribers: dict[str, list[asyncio.Queue[dict[str, Any]]]] = defaultdict(list)
        self._event_history: dict[str, list[dict[str, Any]]] = defaultdict(list)
        self._active_tasks: dict[str, asyncio.Task[None]] = {}

    def _publish(self, run_id: str, event_type: str, data: dict[str, Any]) -> None:
        payload = {"type": event_type, "timestamp": utc_now_iso(), **data}
        self._event_history[run_id].append(payload)
        for q in list(self._subscribers.get(run_id, [])):
            q.put_nowait(payload)

    async def subscribe(self, run_id: str) -> AsyncIterator[dict[str, Any]]:
        """Yield historical + live events for a run until terminal state."""
        queue: asyncio.Queue[dict[str, Any]] = asyncio.Queue()
        self._subscribers[run_id].append(queue)
        try:
            for past in list(self._event_history.get(run_id, [])):
                yield past
                if past.get("type") in ("completed", "failed"):
                    return
            run = self.db.get_run(run_id)
            if run and run.status in ("completed", "failed"):
                yield {"type": run.status, "run": run.model_dump()}
                return

            while True:
                try:
                    ev = await asyncio.wait_for(queue.get(), timeout=20.0)
                    yield ev
                    if ev.get("type") in ("completed", "failed"):
                        return
                except asyncio.TimeoutError:
                    yield {"type": "heartbeat", "timestamp": utc_now_iso()}
        finally:
            if queue in self._subscribers.get(run_id, []):
                self._subscribers[run_id].remove(queue)

    def _sync_manifest_to_db(self, diagnosis_id: str, run_id: str) -> None:
        """Mirror Storage v2 manifest state and document summaries into SQLite immediately."""
        manifest = self.store.read_manifest(diagnosis_id)
        if not manifest:
            return
        bib = self.store.read_bibliography(diagnosis_id)
        if bib:
            papers, exts, bib_md = bib
            entry = manifest.documents.get("bibliography")
            self.db.save_document(
                diagnosis_id=diagnosis_id,
                doc_type="bibliography",
                status=entry.status if entry else "ready",
                run_id=run_id,
                content_md=bib_md,
                payload_json=json.dumps(
                    {
                        "papers": [p.model_dump() for p in papers],
                        "extractions": [e.model_dump() for e in exts],
                    },
                    ensure_ascii=False,
                ),
                content_sha256=entry.sha256 if entry else "",
                word_count=entry.word_count if entry else 0,
            )
        an = self.store.read_analysis(diagnosis_id)
        if an:
            analysis, _, an_md, prelim = an
            entry = manifest.documents.get("analysis")
            self.db.save_document(
                diagnosis_id=diagnosis_id,
                doc_type="analysis",
                status=entry.status if entry else ("preliminary" if prelim else "ready"),
                run_id=run_id,
                content_md=an_md,
                payload_json=analysis.model_dump_json(),
                content_sha256=entry.sha256 if entry else "",
                word_count=entry.word_count if entry else 0,
            )
        hub_res = self.store.read_core_hub(diagnosis_id)
        if hub_res:
            hub, main_md = hub_res
            entry = manifest.documents.get("main")
            self.db.save_document(
                diagnosis_id=diagnosis_id,
                doc_type="main",
                status=entry.status if entry else "ready",
                run_id=hub.run_id or run_id,
                content_md=main_md,
                payload_json=hub.model_dump_json(),
                content_sha256=entry.sha256 if entry else "",
                word_count=entry.word_count if entry else 0,
                audit_score=entry.audit_score if entry else manifest.audit_score,
                audit_grade=entry.audit_grade if entry else manifest.audit_grade,
            )
        for tier_key in ("novice", "intermediate", "expert"):
            tr_res = self.store.read_tier(diagnosis_id, tier_key)
            if tr_res:
                t_rep, t_md = tr_res
                entry = manifest.documents.get(tier_key)
                self.db.save_document(
                    diagnosis_id=diagnosis_id,
                    doc_type=tier_key,
                    status=entry.status if entry else "ready",
                    run_id=t_rep.run_id or run_id,
                    content_md=t_md,
                    payload_json=t_rep.model_dump_json(),
                    content_sha256=entry.sha256 if entry else "",
                    word_count=entry.word_count if entry else 0,
                    audit_score=entry.audit_score if entry else None,
                    audit_grade=entry.audit_grade if entry else None,
                )
        avail_map = {k: v.status for k, v in manifest.documents.items()}
        r_status = "researched" if manifest.research_level in ("core_hub", "complete_with_tiers") else "unresearched"
        self.db.update_diagnosis_manifest_state(
            diagnosis_id=diagnosis_id,
            available_docs=avail_map,
            manifest_sha256=manifest.manifest_sha256,
            research_status=r_status,
            latest_run_id=manifest.run_id or run_id,
            audit_score=manifest.audit_score,
            validity_index=manifest.validity_index,
            controversy_index=manifest.controversy_index,
            bps_bio=manifest.bps_overall.bio if manifest.bps_overall else None,
            bps_psycho=manifest.bps_overall.psycho if manifest.bps_overall else None,
            bps_social=manifest.bps_overall.social if manifest.bps_overall else None,
            interdisciplinary_cohesion=manifest.interdisciplinary_cohesion,
            weird_pct=manifest.weird_pct,
            paper_count=manifest.paper_count,
            extracted_count=manifest.extracted_count,
            research_depth_score=manifest.research_depth_score,
            research_depth_tier=manifest.research_depth_tier,
        )

    # ------------------------------------------------------------------
    # Core Research Pipeline (Default: Executive Hub, Tiers On-Demand)
    # ------------------------------------------------------------------

    def start_run(
        self,
        *,
        diagnosis_id: str,
        depth: ResearchDepth = ResearchDepth.STANDARD,
        max_cost_usd: float | None = None,
        start_from_stage: str | None = None,
        include_tiers: bool = False,
    ) -> ResearchRun:
        node = self.db.get_diagnosis(diagnosis_id)
        if not node:
            raise KeyError(f"Diagnosis '{diagnosis_id}' not found.")

        cap = (
            max_cost_usd
            if max_cost_usd is not None
            else (
                settings.default_deep_max_cost_usd
                if depth == ResearchDepth.DEEP
                else settings.default_standard_max_cost_usd
            )
        )
        run_id = f"run_{uuid.uuid4().hex[:12]}"
        run = ResearchRun(
            run_id=run_id,
            diagnosis_id=diagnosis_id,
            depth=depth,
            max_cost_usd=cap,
            job_type="core",
            status="queued",
            current_stage="queued",
            progress_pct=0,
            stage_status={s: "pending" for s in STAGES},
        )
        self.db.save_run(run)
        self.db.update_diagnosis_research_state(diagnosis_id, research_status="running")

        task = asyncio.create_task(
            self._execute_pipeline(
                run=run,
                start_from_stage=start_from_stage,
                include_tiers=include_tiers,
            )
        )
        self._active_tasks[run_id] = task
        return run

    async def execute_sync(
        self,
        *,
        diagnosis_id: str,
        depth: ResearchDepth = ResearchDepth.STANDARD,
        max_cost_usd: float | None = None,
        start_from_stage: str | None = None,
        include_tiers: bool = False,
        openalex: OpenAlexClient | None = None,
        epmc: EuropePMCClient | None = None,
    ) -> ResearchRun:
        """Run the core pipeline inline (useful for CLI runs and automated tests)."""
        node = self.db.get_diagnosis(diagnosis_id)
        if not node:
            raise KeyError(f"Diagnosis '{diagnosis_id}' not found.")
        cap = (
            max_cost_usd
            if max_cost_usd is not None
            else (
                settings.default_deep_max_cost_usd
                if depth == ResearchDepth.DEEP
                else settings.default_standard_max_cost_usd
            )
        )
        run_id = f"run_{uuid.uuid4().hex[:12]}"
        run = ResearchRun(
            run_id=run_id,
            diagnosis_id=diagnosis_id,
            depth=depth,
            max_cost_usd=cap,
            job_type="core",
            status="queued",
            current_stage="queued",
            progress_pct=0,
            stage_status={s: "pending" for s in STAGES},
        )
        self.db.save_run(run)
        self.db.update_diagnosis_research_state(diagnosis_id, research_status="running")
        await self._execute_pipeline(
            run=run,
            start_from_stage=start_from_stage,
            include_tiers=include_tiers,
            openalex=openalex,
            epmc=epmc,
        )
        return self.db.get_run(run_id) or run

    async def _execute_pipeline(
        self,
        *,
        run: ResearchRun,
        start_from_stage: str | None = None,
        include_tiers: bool = False,
        openalex: OpenAlexClient | None = None,
        epmc: EuropePMCClient | None = None,
    ) -> None:
        tracker = CostTracker(max_cost_usd=run.max_cost_usd)
        oa = openalex or OpenAlexClient()
        pm = epmc or EuropePMCClient()

        node = self.db.get_diagnosis(run.diagnosis_id)
        assert node is not None
        diag_names = {d.id: d.name for d in self.db.list_diagnoses()}

        def update_run(stage: str, pct: int, stage_state: str = "running", msg: str = "") -> None:
            run.status = "running"
            run.current_stage = stage
            run.progress_pct = pct
            if stage in run.stage_status:
                run.stage_status[stage] = stage_state
            run.total_cost_usd = tracker.total_cost_usd
            self.db.save_run(run)
            self._publish(
                run.run_id,
                "progress",
                {
                    "stage": stage,
                    "progress_pct": pct,
                    "stage_status": dict(run.stage_status),
                    "total_cost_usd": tracker.total_cost_usd,
                    "max_cost_usd": run.max_cost_usd,
                    "message": msg,
                },
            )

        def emit_stage(stage: str, payload: dict[str, Any]) -> None:
            run.total_cost_usd = tracker.total_cost_usd
            self._publish(
                run.run_id,
                "log",
                {
                    "stage": stage,
                    "total_cost_usd": tracker.total_cost_usd,
                    "max_cost_usd": run.max_cost_usd,
                    **payload,
                },
            )

        try:
            start_idx = STAGES.index(start_from_stage) if start_from_stage in STAGES else 0
            has_existing_hub = self.store.read_core_hub(node.id) is not None
            prev_bib_on_disk = self.store.read_bibliography(node.id)

            # Collect any paper IDs already cited in existing hub or tier pages so re-runs never break citations
            existing_cited_ids: set[str] = set()
            ddir = self.store.diag_dir(node.id)
            for fname in ("main.md", "novice.md", "intermediate.md", "expert.md"):
                fpath = ddir / fname
                if fpath.exists():
                    existing_cited_ids.update(
                        re.findall(r"\bP-[A-Z0-9]{6,16}\b", fpath.read_text(encoding="utf-8"))
                    )

            prev_run_id = node.latest_run_id
            if not prev_run_id and start_idx > 0:
                for past in self.db.list_runs_for_diagnosis(node.id):
                    if past.run_id != run.run_id and self.db.get_papers(past.run_id):
                        prev_run_id = past.run_id
                        break

            # Stage 1 (Agent 2): Stratified Literature Discovery
            global_hist: dict[int, int] = {}
            if start_idx == 0 or not prev_run_id:
                update_run("discovery", 8, "running", "Agent 2: Discovering interdisciplinary literature...")
                papers, global_hist = await discover_literature(
                    node=node,
                    run_id=run.run_id,
                    depth=run.depth,
                    openalex=oa,
                    epmc=pm,
                    llm=self.llm,
                    tracker=tracker,
                    emit=emit_stage,
                )
                # Preserve any papers still cited by existing hub or reading-level pages
                if prev_bib_on_disk and existing_cited_ids:
                    cur_ids = {p.id for p in papers}
                    for old_p in prev_bib_on_disk[0]:
                        if old_p.id in existing_cited_ids and old_p.id not in cur_ids:
                            papers.append(old_p.model_copy(update={"run_id": run.run_id}))
                            cur_ids.add(old_p.id)
                self.db.save_papers(run.run_id, papers)
                update_run("discovery", 22, "done", f"Cataloged {len(papers)} verified papers.")
            else:
                papers = [
                    p.model_copy(update={"run_id": run.run_id})
                    for p in self.db.get_papers(prev_run_id)
                ]
                self.db.save_papers(run.run_id, papers)
                update_run("discovery", 22, "skipped", f"Reused {len(papers)} cataloged papers from previous run.")

            # Stage 2 (Agent 3): Paper Extraction & Verbatim Quote Verification
            if start_idx <= 1 or not prev_run_id:
                update_run("extraction", 28, "running", "Agent 3: Mining evidence and verifying verbatim quotes...")
                extractions = await extract_corpus(
                    papers=papers,
                    node=node,
                    llm=self.llm,
                    tracker=tracker,
                    emit=emit_stage,
                )
                # Preserve prior extractions for retained cited papers if not re-extracted in this run
                if prev_bib_on_disk and existing_cited_ids:
                    ext_ids = {e.paper_id for e in extractions}
                    for old_e in prev_bib_on_disk[1]:
                        if old_e.paper_id in existing_cited_ids and old_e.paper_id not in ext_ids:
                            extractions.append(old_e.model_copy(update={"run_id": run.run_id}))
                            ext_ids.add(old_e.paper_id)
                self.db.save_papers(run.run_id, papers)
                self.db.save_extractions(run.run_id, extractions)
                update_run("extraction", 52, "done", f"Extracted structured evidence from {len(extractions)} papers.")
            else:
                extractions = [
                    e.model_copy(update={"run_id": run.run_id})
                    for e in self.db.get_extractions(prev_run_id)
                ]
                self.db.save_extractions(run.run_id, extractions)
                update_run("extraction", 52, "skipped", f"Reused {len(extractions)} paper extractions.")

            # When no hub exists yet, persist Bibliography early so paid discovery/extraction work isn't lost.
            # When a hub already exists, hold back live disk writes until synthesis & audit succeed (Finding #11).
            if not has_existing_hub:
                self.store.write_bibliography(
                    node=node, run_id=run.run_id, papers=papers, extractions=extractions, preliminary=False
                )

            # Stage 3 (Agent 5): Deterministic Bibliometrics & Cross-Discipline Citation Matrix
            if start_idx <= 2 or not prev_run_id:
                update_run("analysis", 58, "running", "Agent 5: Computing bibliometrics and cross-discipline matrix...")
                analysis = await compute_bibliometric_analysis(
                    node=node,
                    run_id=run.run_id,
                    papers=papers,
                    extractions=extractions,
                    global_year_histogram=global_hist,
                    db=self.db,
                    openalex=oa,
                    epmc=pm,
                    persist_edges=(not has_existing_hub),
                    emit=emit_stage,
                )
                self.db.save_analysis(analysis)
                update_run("analysis", 70, "done", "Quantitative data analysis and comorbidity updates complete.")
            else:
                prev_analysis = self.db.get_analysis(prev_run_id)
                assert prev_analysis is not None
                analysis = prev_analysis.model_copy(update={"run_id": run.run_id})
                self.db.save_analysis(analysis)
                update_run("analysis", 70, "skipped", "Reused previous bibliometric analysis.")

            if not has_existing_hub:
                edges = self.db.list_edges_for_diagnosis(node.id)
                self.store.write_analysis(
                    node=node, analysis=analysis, edges=edges, diag_names=diag_names, preliminary=False
                )

            def _commit_deferred_base_docs() -> None:
                """Persist bibliography, verified edges, and analysis atomically once a re-run finishes audit."""
                if not has_existing_hub:
                    return
                from backend.agents.analysis import build_verified_edges_from_updates

                deferred_edges = build_verified_edges_from_updates(node.id, analysis.comorbidity_updates)
                if deferred_edges:
                    self.db.upsert_edges_bulk(deferred_edges)
                    self.db.recompute_graph_metrics()
                all_node_edges = self.db.list_edges_for_diagnosis(node.id)
                self.store.write_bibliography(
                    node=node,
                    run_id=run.run_id,
                    papers=papers,
                    extractions=extractions,
                    preliminary=False,
                    mark_downstream_stale=False,
                )
                self.store.write_analysis(
                    node=node,
                    analysis=analysis,
                    edges=all_node_edges,
                    diag_names=diag_names,
                    preliminary=False,
                    mark_main_stale=False,
                )

            # Stage 4 & 5: Decoupled Executive Hub (default) OR Legacy All-Tiers Run
            if include_tiers:
                if start_idx <= 3 or not prev_run_id:
                    update_run("synthesis", 74, "running", "Agent 4: Synthesizing 11 modules across all 3 reader levels...")
                    report = await synthesize_diagnosis_report(
                        node=node,
                        run_id=run.run_id,
                        papers=papers,
                        extractions=extractions,
                        analysis=analysis,
                        llm=self.llm,
                        tracker=tracker,
                        emit=emit_stage,
                    )
                    self.db.save_report(report)
                    update_run("synthesis", 88, "done", f"Synthesized {len(report.modules)} modules across 3 tiers.")
                else:
                    prev_report = self.db.get_report(prev_run_id)
                    assert prev_report is not None
                    report = prev_report.model_copy(update={"run_id": run.run_id})
                    self.db.save_report(report)
                    update_run("synthesis", 88, "skipped", "Reused previous synthesis report.")

                update_run("audit", 92, "running", "Agent 6: Auditing citations, quotes, balance, and tier fidelity...")
                scorecard, repair_mods = await audit_diagnosis_report(
                    node=node,
                    report=report,
                    papers=papers,
                    extractions=extractions,
                    analysis=analysis,
                    llm=self.llm,
                    tracker=tracker,
                    auto_repaired=False,
                    emit=emit_stage,
                )
                if repair_mods and (tracker.total_cost_usd + 0.15 < tracker.max_cost_usd):
                    emit_stage("audit", {"message": f"Audit flagged {len(repair_mods)} module(s) for targeted auto-repair..."})
                    feedback_lines = list(scorecard.flagged_caveats)
                    for sc in scorecard.epistemic.claim_spot_checks:
                        if sc.verdict in ("unsupported", "overstated"):
                            feedback_lines.append(f"[{sc.module_id}] {sc.verdict}: {sc.claim} ({sc.note})")
                    report = await repair_report_modules(
                        node=node,
                        report=report,
                        papers=papers,
                        extractions=extractions,
                        analysis=analysis,
                        flagged_module_ids=repair_mods,
                        audit_feedback="\n".join(feedback_lines),
                        llm=self.llm,
                        tracker=tracker,
                    )
                    self.db.save_report(report)
                    scorecard, _ = await audit_diagnosis_report(
                        node=node,
                        report=report,
                        papers=papers,
                        extractions=extractions,
                        analysis=analysis,
                        llm=self.llm,
                        tracker=tracker,
                        auto_repaired=True,
                        emit=emit_stage,
                    )

                _commit_deferred_base_docs()

                # Mirror legacy full report into Storage v2 Core Hub + 3 separate tier documents
                mod5 = next((m for m in report.modules if m.module_id == "interdisciplinary_interfaces"), None)
                mod6 = next((m for m in report.modules if m.module_id == "mainstream_vs_fringe"), None)
                hub = CoreHubReport(
                    diagnosis_id=node.id,
                    run_id=run.run_id,
                    overview_md=report.executive_summary.intermediate,
                    key_takeaways=[
                        KeyTakeaway(
                            dimension_id=m.module_id,
                            title=m.title,
                            takeaway=m.summary_takeaway,
                            citations=m.key_citations[:5],
                        )
                        for m in report.modules
                    ],
                    discipline_perspectives=mod5.discipline_perspectives if mod5 else [],
                    theory_comparisons=mod6.theory_comparisons if mod6 else [],
                    validity_index=report.validity_index,
                    controversy_index=report.controversy_index,
                    bps_overall=report.bps_overall,
                    interdisciplinary_cohesion=report.interdisciplinary_cohesion,
                    model_used=report.model_used,
                    revision_count=report.revision_count,
                )
                _, main_sha = self.store.write_core_hub(node=node, hub=hub, mark_existing_tiers_stale=False)
                for lvl in (ReaderLevel.NOVICE, ReaderLevel.INTERMEDIATE, ReaderLevel.EXPERT):
                    t_rep = TierReport(
                        diagnosis_id=node.id,
                        run_id=run.run_id,
                        tier=lvl,
                        executive_summary_md=getattr(report.executive_summary, lvl.value),
                        modules=[
                            TierModuleContent(
                                module_id=m.module_id,
                                title=m.title,
                                summary_takeaway=m.summary_takeaway,
                                body_md=getattr(m, f"{lvl.value}_md"),
                                key_citations=m.key_citations,
                            )
                            for m in report.modules
                        ],
                        based_on_main_sha256=main_sha,
                        model_used=report.model_used,
                        revision_count=report.revision_count,
                    )
                    self.store.write_tier(node=node, tier_report=t_rep)
                    self.store.write_audit(diagnosis_id=node.id, scope=lvl.value, scorecard=scorecard)
                    self.db.save_scoped_audit(node.id, lvl.value, scorecard)
                self.store.write_audit(diagnosis_id=node.id, scope="base", scorecard=scorecard)
                self.db.save_scoped_audit(node.id, "base", scorecard)
            else:
                # Phase 2 Default: Executive Core Hub ONLY (Novice/Intermediate/Expert generated on demand!)
                update_run("synthesis", 74, "running", "Agent 4: Synthesizing Executive Hub (on-demand tiers skipped)...")
                hub = await synthesize_core_hub(
                    node=node,
                    run_id=run.run_id,
                    papers=papers,
                    extractions=extractions,
                    analysis=analysis,
                    llm=self.llm,
                    tracker=tracker,
                    emit=emit_stage,
                )
                update_run("synthesis", 88, "done", f"Executive Hub synthesized ({len(hub.key_takeaways)}/11 takeaways).")

                update_run("audit", 92, "running", "Agent 6: Auditing Executive Hub citations, quotes, and epistemic balance...")
                scorecard, repair_sections = await audit_core_hub(
                    node=node,
                    hub=hub,
                    papers=papers,
                    extractions=extractions,
                    analysis=analysis,
                    llm=self.llm,
                    tracker=tracker,
                    auto_repaired=False,
                    emit=emit_stage,
                )
                if repair_sections and (tracker.total_cost_usd + 0.12 < tracker.max_cost_usd):
                    emit_stage("audit", {"message": f"Audit flagged {len(repair_sections)} hub section(s) for targeted auto-repair..."})
                    feedback_lines = list(scorecard.flagged_caveats)
                    for sc in scorecard.epistemic.claim_spot_checks:
                        if sc.verdict in ("unsupported", "overstated"):
                            feedback_lines.append(f"[{sc.module_id}] {sc.verdict}: {sc.claim} ({sc.note})")
                    hub = await repair_core_hub(
                        node=node,
                        hub=hub,
                        papers=papers,
                        extractions=extractions,
                        analysis=analysis,
                        audit_feedback="\n".join(feedback_lines),
                        llm=self.llm,
                        tracker=tracker,
                    )
                    scorecard, _ = await audit_core_hub(
                        node=node,
                        hub=hub,
                        papers=papers,
                        extractions=extractions,
                        analysis=analysis,
                        llm=self.llm,
                        tracker=tracker,
                        auto_repaired=True,
                        emit=emit_stage,
                    )

                _commit_deferred_base_docs()
                self.store.write_core_hub(node=node, hub=hub, mark_existing_tiers_stale=True)
                self.store.write_audit(diagnosis_id=node.id, scope="base", scorecard=scorecard)
                self.db.save_scoped_audit(node.id, "base", scorecard)

            self.db.save_audit(scorecard)
            run.stage_status["audit"] = "done"
            run.status = "completed"
            run.current_stage = "completed"
            run.progress_pct = 100
            run.total_cost_usd = tracker.total_cost_usd
            run.completed_at = utc_now_iso()
            self.db.save_run(run)

            self._sync_manifest_to_db(node.id, run.run_id)

            self._publish(
                run.run_id,
                "completed",
                {
                    "run": run.model_dump(),
                    "audit_score": scorecard.overall_score,
                    "audit_grade": scorecard.grade,
                    "message": (
                        f"Dossier ready! Audit Grade {scorecard.grade} ({scorecard.overall_score}/100) · "
                        f"Total cost ${tracker.total_cost_usd:.4f}."
                    ),
                },
            )
        except Exception as exc:
            run.status = "failed"
            run.error_message = str(exc)
            run.total_cost_usd = tracker.total_cost_usd
            run.completed_at = utc_now_iso()
            if run.current_stage in run.stage_status:
                run.stage_status[run.current_stage] = "failed"
            self.db.save_run(run)
            prev_status = "researched" if node.latest_run_id else "failed"
            self.db.update_diagnosis_research_state(node.id, research_status=prev_status)
            self._publish(
                run.run_id,
                "failed",
                {
                    "error": str(exc),
                    "total_cost_usd": tracker.total_cost_usd,
                    "run": run.model_dump(),
                },
            )
        finally:
            self._active_tasks.pop(run.run_id, None)

    # ------------------------------------------------------------------
    # On-Demand Reading-Level Tier Generation (Novice / Intermediate / Expert)
    # ------------------------------------------------------------------

    def _resolve_base_corpus(self, diagnosis_id: str) -> tuple[DiagnosisNode, str, list[Any], list[Any], Any, CoreHubReport | None, str]:
        node = self.db.get_diagnosis(diagnosis_id)
        if not node:
            raise KeyError(f"Diagnosis '{diagnosis_id}' not found.")

        parent_run_id = node.latest_run_id
        manifest = self.store.read_manifest(diagnosis_id)
        if not parent_run_id and manifest and manifest.run_id:
            parent_run_id = manifest.run_id

        papers = self.db.get_papers(parent_run_id) if parent_run_id else []
        extractions = self.db.get_extractions(parent_run_id) if parent_run_id else []
        analysis = self.db.get_analysis(parent_run_id) if parent_run_id else None

        if not papers:
            bib = self.store.read_bibliography(diagnosis_id)
            if bib:
                papers, extractions, _ = bib
        if analysis is None:
            an = self.store.read_analysis(diagnosis_id)
            if an:
                analysis = an[0]
        if not papers or analysis is None:
            raise ValueError(
                f"Diagnosis '{diagnosis_id}' does not yet have a researched base corpus & analysis. "
                "Run core research first before generating reading-level tiers."
            )

        hub_res = self.store.read_core_hub(diagnosis_id)
        core_hub = hub_res[0] if hub_res else None
        main_sha = manifest.documents["main"].sha256 if (manifest and manifest.documents.get("main")) else ""
        return node, (parent_run_id or f"base_{diagnosis_id[:10]}"), papers, extractions, analysis, core_hub, main_sha

    def start_tier_run(
        self,
        *,
        diagnosis_id: str,
        tier: ReaderLevel,
        max_cost_usd: float | None = None,
    ) -> ResearchRun:
        _node, parent_run_id, *_ = self._resolve_base_corpus(diagnosis_id)
        cap = max_cost_usd if max_cost_usd is not None else 0.75
        run_id = f"tier_{tier.value[:3]}_{uuid.uuid4().hex[:10]}"
        run = ResearchRun(
            run_id=run_id,
            diagnosis_id=diagnosis_id,
            depth=ResearchDepth.STANDARD,
            max_cost_usd=cap,
            job_type="tier",
            target_tier=tier,
            parent_run_id=parent_run_id,
            status="queued",
            current_stage="queued",
            progress_pct=0,
            stage_status={s: "pending" for s in TIER_STAGES},
        )
        self.db.save_run(run)
        task = asyncio.create_task(self._execute_tier_job(run=run, tier=tier))
        self._active_tasks[run_id] = task
        return run

    async def execute_tier_sync(
        self,
        *,
        diagnosis_id: str,
        tier: ReaderLevel,
        max_cost_usd: float | None = None,
    ) -> ResearchRun:
        _node, parent_run_id, *_ = self._resolve_base_corpus(diagnosis_id)
        cap = max_cost_usd if max_cost_usd is not None else 0.75
        run_id = f"tier_{tier.value[:3]}_{uuid.uuid4().hex[:10]}"
        run = ResearchRun(
            run_id=run_id,
            diagnosis_id=diagnosis_id,
            depth=ResearchDepth.STANDARD,
            max_cost_usd=cap,
            job_type="tier",
            target_tier=tier,
            parent_run_id=parent_run_id,
            status="queued",
            current_stage="queued",
            progress_pct=0,
            stage_status={s: "pending" for s in TIER_STAGES},
        )
        self.db.save_run(run)
        await self._execute_tier_job(run=run, tier=tier)
        return self.db.get_run(run_id) or run

    async def _execute_tier_job(self, *, run: ResearchRun, tier: ReaderLevel) -> None:
        tracker = CostTracker(max_cost_usd=run.max_cost_usd)
        tier_key = tier.value

        def update_run(stage: str, pct: int, stage_state: str = "running", msg: str = "") -> None:
            run.status = "running"
            run.current_stage = stage
            run.progress_pct = pct
            if stage in run.stage_status:
                run.stage_status[stage] = stage_state
            run.total_cost_usd = tracker.total_cost_usd
            self.db.save_run(run)
            self._publish(
                run.run_id,
                "progress",
                {
                    "stage": stage,
                    "tier": tier_key,
                    "progress_pct": pct,
                    "stage_status": dict(run.stage_status),
                    "total_cost_usd": tracker.total_cost_usd,
                    "max_cost_usd": run.max_cost_usd,
                    "message": msg,
                },
            )

        def emit_stage(stage: str, payload: dict[str, Any]) -> None:
            run.total_cost_usd = tracker.total_cost_usd
            self._publish(
                run.run_id,
                "log",
                {
                    "stage": stage,
                    "tier": tier_key,
                    "total_cost_usd": tracker.total_cost_usd,
                    "max_cost_usd": run.max_cost_usd,
                    **payload,
                },
            )

        try:
            node, parent_run_id, papers, extractions, analysis, core_hub, main_sha = self._resolve_base_corpus(
                run.diagnosis_id
            )
            update_run(
                "synthesis",
                20,
                "running",
                f"Agent 4: Generating standalone {tier_key.title()} 11-module page (reusing verified corpus)...",
            )
            tier_report = await synthesize_tier_report(
                node=node,
                run_id=run.run_id,
                tier=tier,
                papers=papers,
                extractions=extractions,
                analysis=analysis,
                core_hub=core_hub,
                based_on_main_sha256=main_sha,
                llm=self.llm,
                tracker=tracker,
                emit=emit_stage,
            )
            update_run("synthesis", 70, "done", f"Synthesized {len(tier_report.modules)}/11 {tier_key.title()} modules.")

            update_run("audit", 80, "running", f"Agent 6: Auditing {tier_key.title()} citations and register fidelity...")
            scorecard, repair_mods = await audit_tier_report(
                node=node,
                tier_report=tier_report,
                core_hub=core_hub,
                papers=papers,
                extractions=extractions,
                analysis=analysis,
                llm=self.llm,
                tracker=tracker,
                auto_repaired=False,
                emit=emit_stage,
            )
            if repair_mods and (tracker.total_cost_usd + 0.12 < tracker.max_cost_usd):
                emit_stage("audit", {"message": f"Repairing {len(repair_mods)} flagged {tier_key} module(s)..."})
                feedback_lines = list(scorecard.flagged_caveats)
                for sc in scorecard.epistemic.claim_spot_checks:
                    if sc.verdict in ("unsupported", "overstated"):
                        feedback_lines.append(f"[{sc.module_id}] {sc.verdict}: {sc.claim} ({sc.note})")
                tier_report = await repair_tier_report(
                    node=node,
                    tier_report=tier_report,
                    papers=papers,
                    extractions=extractions,
                    analysis=analysis,
                    flagged_module_ids=repair_mods,
                    audit_feedback="\n".join(feedback_lines),
                    llm=self.llm,
                    tracker=tracker,
                )
                scorecard, _ = await audit_tier_report(
                    node=node,
                    tier_report=tier_report,
                    core_hub=core_hub,
                    papers=papers,
                    extractions=extractions,
                    analysis=analysis,
                    llm=self.llm,
                    tracker=tracker,
                    auto_repaired=True,
                    emit=emit_stage,
                )

            self.store.write_tier(node=node, tier_report=tier_report)
            self.store.write_audit(diagnosis_id=node.id, scope=tier_key, scorecard=scorecard)
            self.db.save_scoped_audit(node.id, tier_key, scorecard)
            self._sync_manifest_to_db(node.id, parent_run_id)

            run.stage_status["audit"] = "done"
            run.status = "completed"
            run.current_stage = "completed"
            run.progress_pct = 100
            run.total_cost_usd = tracker.total_cost_usd
            run.completed_at = utc_now_iso()
            self.db.save_run(run)

            self._publish(
                run.run_id,
                "completed",
                {
                    "run": run.model_dump(),
                    "tier": tier_key,
                    "audit_score": scorecard.overall_score,
                    "audit_grade": scorecard.grade,
                    "message": (
                        f"{tier_key.title()} page ready! Audit Grade {scorecard.grade} "
                        f"({scorecard.overall_score}/100) · Cost ${tracker.total_cost_usd:.4f}."
                    ),
                },
            )
        except Exception as exc:
            run.status = "failed"
            run.error_message = str(exc)
            run.total_cost_usd = tracker.total_cost_usd
            run.completed_at = utc_now_iso()
            if run.current_stage in run.stage_status:
                run.stage_status[run.current_stage] = "failed"
            self.db.save_run(run)
            self._publish(
                run.run_id,
                "failed",
                {
                    "tier": tier_key,
                    "error": str(exc),
                    "total_cost_usd": tracker.total_cost_usd,
                    "run": run.model_dump(),
                },
            )
        finally:
            self._active_tasks.pop(run.run_id, None)
