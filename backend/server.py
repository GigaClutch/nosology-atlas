"""Unified FastAPI server serving split per-document REST + SSE API and compiled React frontend."""

from __future__ import annotations

import json
import re
from contextlib import asynccontextmanager
from typing import Any, AsyncIterator

import uvicorn
from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware

from backend.agents.nosology import expand_catalog_with_agent, seed_atlas_if_empty
from backend.config import ROOT_DIR, settings
from backend.db import AtlasDB
from backend.llm.gateway import CostTracker, LLMGateway, LLMNotConfiguredError
from backend.models import (
    AddDiagnosisRequest,
    CoreHubReport,
    DISCIPLINE_LABELS,
    DocumentEntry,
    DossierManifest,
    GenerateTierRequest,
    PaperExtraction,
    PaperRecord,
    REPORT_MODULES,
    ReaderLevel,
    ResearchDepth,
    ScopedAuditRecord,
    StartResearchRequest,
    TierReport,
)
from backend.orchestrator import PipelineOrchestrator
from backend.storage.dossier_store import DossierStore
from backend.storage.renderers import build_citations_index

db = AtlasDB()
store = DossierStore()
llm_gateway = LLMGateway()
orchestrator = PipelineOrchestrator(db=db, llm=llm_gateway, store=store)

ALLOWED_WRITE_ORIGINS = {"https://gigaclutch.github.io"}
LOCAL_ORIGIN_RE = re.compile(r"^http://(localhost|127\.0\.0\.1)(:\d+)?$")


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    seed_atlas_if_empty(db)
    db.mark_interrupted_runs_failed("Interrupted by a server restart")
    yield


app = FastAPI(
    title="Nosology Atlas API",
    version="0.2.0",
    description="Psychiatric diagnosis mapper and autonomous 6-agent interdisciplinary meta-research platform.",
    lifespan=lifespan,
)

# Restrict Host header to known local addresses to prevent DNS rebinding
_trusted_hosts = sorted({"localhost", "127.0.0.1", settings.host})
app.add_middleware(TrustedHostMiddleware, allowed_hosts=_trusted_hosts)

# Allow localhost dev servers AND public GitHub Pages frontend to connect optionally to local live backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        f"http://localhost:{settings.port}",
        f"http://127.0.0.1:{settings.port}",
        "https://gigaclutch.github.io",
    ],
    allow_origin_regex=r"^http://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.middleware("http")
async def block_cross_site_writes(request: Request, call_next: Any) -> Any:
    """Reject cross-site state-changing requests from unknown origins."""
    origin = request.headers.get("origin")
    if request.method not in ("GET", "HEAD", "OPTIONS") and origin:
        if origin not in ALLOWED_WRITE_ORIGINS and not LOCAL_ORIGIN_RE.match(origin):
            return JSONResponse({"detail": "Cross-site request blocked."}, status_code=403)
    return await call_next(request)


def _effective_manifest(diagnosis_id: str) -> DossierManifest:
    """Return Storage v2 manifest from disk or synthesize an accurate fallback from SQLite."""
    disk_m = store.read_manifest(diagnosis_id)
    if disk_m is not None:
        return disk_m
    node = db.get_diagnosis(diagnosis_id)
    docs_map = db.list_documents_for_diagnosis(diagnosis_id)
    entries: dict[str, DocumentEntry] = {}
    for dt in ("main", "bibliography", "analysis", "novice", "intermediate", "expert", "audit"):
        row = docs_map.get(dt)
        if row:
            entries[dt] = DocumentEntry(
                doc_type=dt,  # type: ignore[arg-type]
                status=str(row["status"]),  # type: ignore[arg-type]
                sha256=str(row.get("content_sha256") or ""),
                word_count=int(row.get("word_count") or 0),
                generated_at=str(row.get("updated_at") or ""),
                audit_score=row.get("audit_score"),  # type: ignore[arg-type]
                audit_grade=row.get("audit_grade"),  # type: ignore[arg-type]
            )
        else:
            entries[dt] = DocumentEntry(doc_type=dt, status="not_generated")  # type: ignore[arg-type]
    has_tiers = any(entries[t].status == "ready" for t in ("novice", "intermediate", "expert"))
    main_ready = entries["main"].status == "ready"
    bib_present = entries["bibliography"].status in ("ready", "preliminary")
    level = (
        "complete_with_tiers"
        if (main_ready and has_tiers)
        else ("core_hub" if main_ready else ("preliminary" if bib_present else "unresearched"))
    )
    run_id = node.latest_run_id if node and node.latest_run_id else ""
    papers = db.get_papers(run_id) if run_id else []
    return DossierManifest(
        diagnosis_id=diagnosis_id,
        run_id=run_id,
        research_level=level,  # type: ignore[arg-type]
        paper_count=len(papers),
        full_text_count=sum(1 for p in papers if p.text_depth == "full_text"),
        validity_index=node.validity_index if node else None,
        controversy_index=node.controversy_index if node else None,
        audit_score=node.audit_score if node else None,
        documents=entries,
    )


def _load_bibliography(diagnosis_id: str, run_id: str | None) -> tuple[list[PaperRecord], list[PaperExtraction], str]:
    bib = store.read_bibliography(diagnosis_id)
    if bib:
        return bib
    if run_id:
        return db.get_papers(run_id), db.get_extractions(run_id), ""
    doc = db.get_document(diagnosis_id, "bibliography")
    if doc:
        raw = json.loads(str(doc.get("payload_json") or "{}"))
        papers = [PaperRecord.model_validate(p) for p in raw.get("papers", [])]
        exts = [PaperExtraction.model_validate(e) for e in raw.get("extractions", [])]
        return papers, exts, str(doc.get("content_md") or "")
    return [], [], ""


@app.get("/api/health")
def health() -> dict[str, Any]:
    diagnoses = db.list_diagnoses()
    researched = sum(1 for d in diagnoses if d.research_status == "researched")
    preliminary = sum(
        1
        for d in diagnoses
        if d.research_status != "researched"
        and d.available_docs.get("bibliography") in ("ready", "preliminary")
    )
    return {
        "status": "ok",
        "static_mode": False,
        "llm_provider": settings.llm_provider,
        "llm_configured": settings.has_active_api_key(),
        "models": {
            "fast": settings.llm_fast_model,
            "synthesis": settings.llm_synthesis_model,
            "audit": settings.llm_audit_model,
        },
        "defaults": {
            "standard_max_cost_usd": settings.default_standard_max_cost_usd,
            "deep_max_cost_usd": settings.default_deep_max_cost_usd,
        },
        "counts": {
            "diagnoses": len(diagnoses),
            "researched": researched,
            "preliminary": preliminary,
            "edges": len(db.list_edges()),
        },
    }


@app.get("/api/atlas")
def get_atlas() -> dict[str, Any]:
    diagnoses = db.list_diagnoses()
    edges = db.list_edges()
    from backend.models import APPROACH_DISCIPLINES, APPROACH_LABELS, DISCIPLINE_TO_APPROACH

    return {
        "diagnoses": [d.model_dump() for d in diagnoses],
        "edges": [e.model_dump() for e in edges],
        "meta": {
            "disciplines": DISCIPLINE_LABELS,
            "approaches": APPROACH_LABELS,
            "discipline_to_approach": DISCIPLINE_TO_APPROACH,
            "approach_disciplines": APPROACH_DISCIPLINES,
            "report_modules": [{"id": mid, "title": title} for mid, title in REPORT_MODULES],
            "total_diagnoses": len(diagnoses),
            "total_edges": len(edges),
            "researched_count": sum(1 for d in diagnoses if d.research_status == "researched"),
            "preliminary_count": sum(
                1
                for d in diagnoses
                if d.research_status != "researched"
                and d.available_docs.get("bibliography") in ("ready", "preliminary")
            ),
        },
    }


@app.get("/api/interdisciplinary")
def get_interdisciplinary_atlas() -> dict[str, Any]:
    from backend.agents.interdisciplinary import compute_interdisciplinary_atlas

    return compute_interdisciplinary_atlas(db, store)


@app.get("/api/path")
def get_shortest_path(
    source: str = Query(..., min_length=1),
    target: str = Query(..., min_length=1),
) -> dict[str, Any]:
    path_ids = db.shortest_path(source, target)
    if not path_ids:
        return {"found": False, "nodes": [], "edges": []}
    edge_lookup: list[dict[str, Any]] = []
    all_edges = db.list_edges()
    for a, b in zip(path_ids, path_ids[1:]):
        match = next(
            (e for e in all_edges if {e.source_id, e.target_id} == {a, b}),
            None,
        )
        if match:
            edge_lookup.append(match.model_dump())
    return {"found": True, "nodes": path_ids, "edges": edge_lookup}


@app.post("/api/diagnoses")
async def add_diagnosis(req: AddDiagnosisRequest) -> dict[str, Any]:
    if not settings.has_active_api_key():
        raise HTTPException(
            status_code=400,
            detail=(
                f"No API key configured for provider '{settings.llm_provider}'. "
                "Copy .env.example to .env and add your API key to use live Agent 1 expansion."
            ),
        )
    tracker = CostTracker(max_cost_usd=0.35)
    try:
        node, edges = await expand_catalog_with_agent(
            db=db, llm=llm_gateway, name=req.name, notes=req.notes, tracker=tracker
        )
        store.write_node_metadata(node)
    except LLMNotConfiguredError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {
        "diagnosis": node.model_dump(),
        "edges_added": [e.model_dump() for e in edges],
        "cost_usd": tracker.total_cost_usd,
    }


# ---------------------------------------------------------------------------
# Phase 2 Split Per-Document Endpoints
# ---------------------------------------------------------------------------


@app.get("/api/diagnoses/{diagnosis_id}/manifest")
def get_diagnosis_manifest(diagnosis_id: str) -> dict[str, Any]:
    node = db.get_diagnosis(diagnosis_id)
    if not node:
        raise HTTPException(status_code=404, detail=f"Diagnosis '{diagnosis_id}' not found.")
    manifest = _effective_manifest(diagnosis_id)
    edges = db.list_edges_for_diagnosis(diagnosis_id)
    runs = db.list_runs_for_diagnosis(diagnosis_id)
    return {
        "diagnosis": node.model_dump(),
        "manifest": manifest.model_dump(),
        "edges": [e.model_dump() for e in edges],
        "runs": [r.model_dump() for r in runs[:10]],
    }


@app.get("/api/diagnoses/{diagnosis_id}/pages/{page_type}")
def get_diagnosis_page(diagnosis_id: str, page_type: str) -> dict[str, Any]:
    valid_pages = {"main", "bibliography", "analysis", "novice", "intermediate", "expert", "audit"}
    if page_type not in valid_pages:
        raise HTTPException(status_code=400, detail=f"Unsupported page_type '{page_type}'.")
    node = db.get_diagnosis(diagnosis_id)
    if not node:
        raise HTTPException(status_code=404, detail=f"Diagnosis '{diagnosis_id}' not found.")

    manifest = _effective_manifest(diagnosis_id)
    run_id = node.latest_run_id or manifest.run_id or None
    edges = db.list_edges_for_diagnosis(diagnosis_id)
    runs = db.list_runs_for_diagnosis(diagnosis_id)

    if page_type == "main":
        hub_res = store.read_core_hub(diagnosis_id)
        hub: CoreHubReport | None = hub_res[0] if hub_res else None
        raw_md = hub_res[1] if hub_res else ""
        if hub is None:
            doc = db.get_document(diagnosis_id, "main")
            if doc and doc.get("payload_json") and doc["payload_json"] != "{}":
                hub = CoreHubReport.model_validate_json(str(doc["payload_json"]))
                raw_md = str(doc.get("content_md") or "")
        papers, exts, _ = _load_bibliography(diagnosis_id, run_id)
        citations_index = build_citations_index(papers, exts) if papers else {}
        scoped_audit = store.read_audit(diagnosis_id)
        audit_base = (
            scoped_audit.base
            if scoped_audit and scoped_audit.base
            else (db.get_scoped_audits(diagnosis_id).get("base") or (db.get_audit(run_id) if run_id else None))
        )
        return {
            "page_type": "main",
            "diagnosis": node.model_dump(),
            "manifest": manifest.model_dump(),
            "status": manifest.documents["main"].status if manifest.documents.get("main") else "not_generated",
            "hub": hub.model_dump() if hub else None,
            "raw_md": raw_md,
            "edges": [e.model_dump() for e in edges],
            "citations_index": citations_index,
            "audit_base": audit_base.model_dump() if audit_base else None,
            "runs": [r.model_dump() for r in runs[:10]],
        }

    if page_type == "bibliography":
        papers, exts, raw_md = _load_bibliography(diagnosis_id, run_id)
        status = (
            manifest.documents["bibliography"].status
            if manifest.documents.get("bibliography")
            else ("ready" if papers else "not_generated")
        )
        return {
            "page_type": "bibliography",
            "diagnosis": node.model_dump(),
            "manifest": manifest.model_dump(),
            "status": status,
            "papers": [p.model_dump() for p in papers],
            "extractions": [e.model_dump() for e in exts],
            "raw_md": raw_md,
            "citations_index": build_citations_index(papers, exts) if papers else {},
        }

    if page_type == "analysis":
        an_res = store.read_analysis(diagnosis_id)
        if an_res:
            analysis, _, raw_md, prelim = an_res
        else:
            analysis = db.get_analysis(run_id) if run_id else None
            doc = db.get_document(diagnosis_id, "analysis")
            raw_md = str(doc.get("content_md") or "") if doc else ""
            prelim = bool(doc and doc.get("status") == "preliminary")
        status = (
            manifest.documents["analysis"].status
            if manifest.documents.get("analysis")
            else ("ready" if analysis else "not_generated")
        )
        return {
            "page_type": "analysis",
            "diagnosis": node.model_dump(),
            "manifest": manifest.model_dump(),
            "status": status,
            "preliminary": prelim,
            "analysis": analysis.model_dump() if analysis else None,
            "edges": [e.model_dump() for e in edges],
            "raw_md": raw_md,
        }

    if page_type in ("novice", "intermediate", "expert"):
        tr_res = store.read_tier(diagnosis_id, page_type)
        tier_rep: TierReport | None = tr_res[0] if tr_res else None
        raw_md = tr_res[1] if tr_res else ""
        if tier_rep is None:
            doc = db.get_document(diagnosis_id, page_type)
            if doc and doc.get("payload_json") and doc["payload_json"] != "{}":
                tier_rep = TierReport.model_validate_json(str(doc["payload_json"]))
                raw_md = str(doc.get("content_md") or "")
        papers, exts, _ = _load_bibliography(diagnosis_id, run_id)
        citations_index = build_citations_index(papers, exts) if papers else {}
        scoped_audit = store.read_audit(diagnosis_id)
        tier_audit = (
            scoped_audit.tiers.get(page_type)
            if scoped_audit
            else db.get_scoped_audits(diagnosis_id).get(page_type)
        )
        status = (
            manifest.documents[page_type].status
            if manifest.documents.get(page_type)
            else ("ready" if tier_rep else "not_generated")
        )
        return {
            "page_type": page_type,
            "tier": page_type,
            "diagnosis": node.model_dump(),
            "manifest": manifest.model_dump(),
            "status": status,
            "report": tier_rep.model_dump() if tier_rep else None,
            "raw_md": raw_md,
            "citations_index": citations_index,
            "audit": tier_audit.model_dump() if tier_audit else None,
        }

    # page_type == "audit"
    scoped = store.read_audit(diagnosis_id)
    if scoped is None:
        auds = db.get_scoped_audits(diagnosis_id)
        base_aud = auds.get("base") or (db.get_audit(run_id) if run_id else None)
        tier_auds = {k: v for k, v in auds.items() if k != "base"}
        if base_aud or tier_auds:
            scoped = ScopedAuditRecord(diagnosis_id=diagnosis_id, base=base_aud, tiers=tier_auds)
    return {
        "page_type": "audit",
        "diagnosis": node.model_dump(),
        "manifest": manifest.model_dump(),
        "status": "ready" if scoped else "not_generated",
        "scoped_audit": scoped.model_dump() if scoped else None,
        "runs": [r.model_dump() for r in runs[:10]],
    }


@app.post("/api/diagnoses/{diagnosis_id}/tiers/{tier}")
async def trigger_tier_generation(
    diagnosis_id: str,
    tier: ReaderLevel,
    req: GenerateTierRequest | None = None,
) -> dict[str, Any]:
    node = db.get_diagnosis(diagnosis_id)
    if not node:
        raise HTTPException(status_code=404, detail=f"Diagnosis '{diagnosis_id}' not found.")
    if not settings.has_active_api_key():
        raise HTTPException(
            status_code=400,
            detail=(
                f"No API key configured for provider '{settings.llm_provider}'. "
                "Add your key to .env in the repository root and restart the server, "
                "or generate reading-level pages locally via CLI."
            ),
        )
    try:
        run = orchestrator.start_tier_run(
            diagnosis_id=diagnosis_id,
            tier=tier,
            max_cost_usd=req.max_cost_usd if req else None,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"run": run.model_dump()}


# ---------------------------------------------------------------------------
# Backward-Compatible Full Dossier Route & Research Trigger
# ---------------------------------------------------------------------------


@app.get("/api/diagnoses/{diagnosis_id}")
def get_diagnosis_dossier(diagnosis_id: str, run_id: str | None = None) -> dict[str, Any]:
    node = db.get_diagnosis(diagnosis_id)
    if not node:
        raise HTTPException(status_code=404, detail=f"Diagnosis '{diagnosis_id}' not found.")

    edges = db.list_edges_for_diagnosis(diagnosis_id)
    runs = db.list_runs_for_diagnosis(diagnosis_id)
    manifest = _effective_manifest(diagnosis_id)
    target_run_id = run_id or node.latest_run_id or manifest.run_id or None

    papers, extractions, _ = _load_bibliography(diagnosis_id, target_run_id)
    analysis = db.get_analysis(target_run_id) if target_run_id else None
    audit = db.get_audit(target_run_id) if target_run_id else None
    hub_res = store.read_core_hub(diagnosis_id)

    return {
        "diagnosis": node.model_dump(),
        "manifest": manifest.model_dump(),
        "edges": [e.model_dump() for e in edges],
        "runs": [r.model_dump() for r in runs[:10]],
        "active_run_id": target_run_id,
        "papers": [p.model_dump() for p in papers],
        "extractions": [e.model_dump() for e in extractions],
        "analysis": analysis.model_dump() if analysis else None,
        "core_hub": hub_res[0].model_dump() if hub_res else None,
        "audit": audit.model_dump() if audit else None,
    }


@app.post("/api/diagnoses/{diagnosis_id}/research")
async def trigger_research(diagnosis_id: str, req: StartResearchRequest) -> dict[str, Any]:
    node = db.get_diagnosis(diagnosis_id)
    if not node:
        raise HTTPException(status_code=404, detail=f"Diagnosis '{diagnosis_id}' not found.")
    if not settings.has_active_api_key():
        raise HTTPException(
            status_code=400,
            detail=(
                f"No API key configured for provider '{settings.llm_provider}'. "
                "Add your key to .env in the repository root and restart the server."
            ),
        )
    run = orchestrator.start_run(
        diagnosis_id=diagnosis_id,
        depth=req.depth,
        max_cost_usd=req.max_cost_usd,
        start_from_stage=req.start_from_stage,
        include_tiers=req.include_tiers,
    )
    return {"run": run.model_dump()}


@app.post("/api/diagnoses/{diagnosis_id}/refresh")
async def refresh_diagnosis_pages(diagnosis_id: str, req: dict[str, Any] | None = None) -> dict[str, Any]:
    """Refresh stale downstream pages (`analysis`, `main`, `novice`/`intermediate`/`expert`, `audit`, or `all_stale`) from the current bibliography."""
    from backend.agents.analysis import compute_bibliometric_analysis
    from backend.models import RefreshRequest

    parsed = RefreshRequest.model_validate(req or {})
    node = db.get_diagnosis(diagnosis_id)
    if not node:
        raise HTTPException(status_code=404, detail=f"Diagnosis '{diagnosis_id}' not found.")

    bib = store.read_bibliography(diagnosis_id)
    if not bib:
        raise HTTPException(status_code=400, detail="No bibliography exists yet to refresh from.")
    papers, exts, _ = bib

    # Deterministic $0 Data Analysis refresh (no LLM API key needed!)
    if parsed.target == "analysis":
        an_res = store.read_analysis(diagnosis_id)
        run_id = an_res[0].run_id if an_res else (node.latest_run_id or f"refresh_{diagnosis_id[:12]}")
        prelim = an_res[3] if an_res else (len(exts) == 0)
        analysis = await compute_bibliometric_analysis(
            node=node,
            run_id=run_id,
            papers=papers,
            extractions=exts,
            global_year_histogram={},
            db=db,
        )
        edges = db.list_edges_for_diagnosis(diagnosis_id)
        diag_names = {d.id: d.name for d in db.list_diagnoses()}
        manifest = store.write_analysis(
            node=node,
            analysis=analysis,
            edges=edges,
            diag_names=diag_names,
            preliminary=prelim,
        )
        db.sync_dossiers_from_disk(store)
        return {"refreshed": ["analysis"], "manifest": manifest.model_dump()}

    # LLM-backed refreshes (tiers, main hub, audit, or all_stale)
    if not settings.has_active_api_key():
        raise HTTPException(
            status_code=400,
            detail=(
                f"No API key configured for provider '{settings.llm_provider}'. "
                "Add your key to .env for live refresh, or use the external Gemini/Claude handoff bundle."
            ),
        )

    if parsed.target in ("novice", "intermediate", "expert"):
        run = orchestrator.start_tier_run(
            diagnosis_id=diagnosis_id,
            tier=ReaderLevel(parsed.target),
            max_cost_usd=parsed.max_cost_usd,
        )
        return {"run": run.model_dump(), "refreshed_target": parsed.target}

    manifest = _effective_manifest(diagnosis_id)
    has_existing_tiers = any(
        manifest.documents.get(t) and manifest.documents[t].status in ("ready", "stale")
        for t in ("novice", "intermediate", "expert")
    )
    run = orchestrator.start_run(
        diagnosis_id=diagnosis_id,
        depth=ResearchDepth.SURVEY if len(papers) >= 120 else ResearchDepth.STANDARD,
        max_cost_usd=parsed.max_cost_usd,
        start_from_stage="extraction" if len(exts) < min(20, len(papers)) else "synthesis",
        include_tiers=(parsed.target == "all_stale" and has_existing_tiers),
    )
    return {"run": run.model_dump(), "refreshed_target": parsed.target}


@app.get("/api/runs/{run_id}")
def get_run_status(run_id: str) -> dict[str, Any]:
    run = db.get_run(run_id)
    if not run:
        raise HTTPException(status_code=404, detail=f"Run '{run_id}' not found.")
    return {"run": run.model_dump()}


@app.get("/api/runs/{run_id}/stream")
async def stream_run_events(run_id: str) -> StreamingResponse:
    run = db.get_run(run_id)
    if not run:
        raise HTTPException(status_code=404, detail=f"Run '{run_id}' not found.")

    async def event_gen() -> AsyncIterator[str]:
        async for ev in orchestrator.subscribe(run_id):
            yield f"data: {json.dumps(ev, ensure_ascii=False)}\n\n"

    return StreamingResponse(
        event_gen(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


# Mount compiled Vite frontend if present (unified single-command local server)
FRONTEND_DIST = ROOT_DIR / "frontend" / "dist"
if FRONTEND_DIST.exists() and (FRONTEND_DIST / "index.html").exists():
    assets_dir = FRONTEND_DIST / "assets"
    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=str(assets_dir)), name="assets")

    @app.get("/{full_path:path}")
    def serve_spa(full_path: str) -> FileResponse:
        if full_path.startswith("api/"):
            raise HTTPException(status_code=404, detail="API route not found.")
        root = FRONTEND_DIST.resolve()
        candidate = (root / full_path).resolve()
        if full_path and candidate.is_relative_to(root) and candidate.is_file():
            return FileResponse(str(candidate))
        return FileResponse(str(root / "index.html"))


def main() -> None:
    seed_atlas_if_empty(db)
    print(f"Nosology Atlas running at http://{settings.host}:{settings.port}/")
    uvicorn.run(
        "backend.server:app",
        host=settings.host,
        port=settings.port,
        reload=False,
    )


if __name__ == "__main__":
    main()
