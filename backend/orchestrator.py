"""Async 6-agent pipeline orchestrator with SSE event broadcasting and stage checkpointing."""

from __future__ import annotations

import asyncio
import uuid
from collections import defaultdict
from typing import Any, AsyncIterator

from backend.agents.analysis import compute_bibliometric_analysis
from backend.agents.audit import audit_diagnosis_report
from backend.agents.discovery import discover_literature
from backend.agents.extraction import extract_corpus
from backend.agents.synthesis import repair_report_modules, synthesize_diagnosis_report
from backend.config import settings
from backend.db import AtlasDB
from backend.llm.gateway import CostTracker, LLMGateway
from backend.models import ResearchDepth, ResearchRun, utc_now_iso
from backend.sources.openalex import OpenAlexClient
from backend.sources.pubmed import EuropePMCClient


STAGES = ["discovery", "extraction", "analysis", "synthesis", "audit"]


class PipelineOrchestrator:
    """Runs the autonomous research pipeline in the background and streams SSE progress events."""

    def __init__(self, db: AtlasDB, llm: LLMGateway | None = None) -> None:
        self.db = db
        self.llm = llm or LLMGateway()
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
            # Replay buffered events first so late-connecting UI clients catch up cleanly
            for past in list(self._event_history.get(run_id, [])):
                yield past
                if past.get("type") in ("completed", "failed"):
                    return
            # If the run already finished before this server instance buffered events, check DB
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

    def start_run(
        self,
        *,
        diagnosis_id: str,
        depth: ResearchDepth = ResearchDepth.STANDARD,
        max_cost_usd: float | None = None,
        start_from_stage: str | None = None,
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
            status="queued",
            current_stage="queued",
            progress_pct=0,
            stage_status={s: "pending" for s in STAGES},
        )
        self.db.save_run(run)
        self.db.update_diagnosis_research_state(diagnosis_id, research_status="running")

        task = asyncio.create_task(
            self._execute_pipeline(run=run, start_from_stage=start_from_stage)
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
        openalex: OpenAlexClient | None = None,
        epmc: EuropePMCClient | None = None,
    ) -> ResearchRun:
        """Run the full pipeline inline (useful for CLI runs and automated end-to-end tests)."""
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
            openalex=openalex,
            epmc=epmc,
        )
        return self.db.get_run(run_id) or run

    async def _execute_pipeline(
        self,
        *,
        run: ResearchRun,
        start_from_stage: str | None = None,
        openalex: OpenAlexClient | None = None,
        epmc: EuropePMCClient | None = None,
    ) -> None:
        tracker = CostTracker(max_cost_usd=run.max_cost_usd)
        oa = openalex or OpenAlexClient()
        pm = epmc or EuropePMCClient()

        node = self.db.get_diagnosis(run.diagnosis_id)
        assert node is not None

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
                # Persist updated paper disciplines alongside extractions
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

            # Stage 4 (Agent 4): 11-Module Synthesis across Novice / Intermediate / Expert
            if start_idx <= 3 or not prev_run_id:
                update_run("synthesis", 74, "running", "Agent 4: Synthesizing 11 modules across 3 reader levels...")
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
                update_run("synthesis", 88, "done", f"Synthesized {len(report.modules)} modules across 3 reading tiers.")
            else:
                prev_report = self.db.get_report(prev_run_id)
                assert prev_report is not None
                report = prev_report.model_copy(update={"run_id": run.run_id})
                self.db.save_report(report)
                update_run("synthesis", 88, "skipped", "Reused previous synthesis report.")

            # Stage 5 (Agent 6): Independent Audit + Bounded Auto-Repair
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

            # Bounded single auto-repair pass if critical citation/evidence issues surfaced and budget allows
            if repair_mods and (tracker.total_cost_usd + 0.15 < tracker.max_cost_usd):
                emit_stage(
                    "audit",
                    {
                        "message": f"Audit flagged {len(repair_mods)} module(s) for targeted auto-repair; revising..."
                    },
                )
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

            self.db.save_audit(scorecard)
            run.stage_status["audit"] = "done"
            run.status = "completed"
            run.current_stage = "completed"
            run.progress_pct = 100
            run.total_cost_usd = tracker.total_cost_usd
            run.completed_at = utc_now_iso()
            self.db.save_run(run)

            self.db.update_diagnosis_research_state(
                diagnosis_id=node.id,
                research_status="researched",
                latest_run_id=run.run_id,
                audit_score=scorecard.overall_score,
                validity_index=analysis.validity_index,
                controversy_index=analysis.controversy_index,
                bps_bio=analysis.bps_overall.bio,
                bps_psycho=analysis.bps_overall.psycho,
                bps_social=analysis.bps_overall.social,
            )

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
            # Restore prior researched state if one existed, otherwise mark failed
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
