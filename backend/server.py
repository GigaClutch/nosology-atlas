"""Unified FastAPI server serving the REST + SSE API and compiled React frontend."""

from __future__ import annotations

import json
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, AsyncIterator

import uvicorn
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles

from backend.agents.nosology import expand_catalog_with_agent, seed_atlas_if_empty
from backend.config import ROOT_DIR, settings
from backend.db import AtlasDB
from backend.llm.gateway import CostTracker, LLMGateway, LLMNotConfiguredError
from backend.models import (
    AddDiagnosisRequest,
    DISCIPLINE_LABELS,
    REPORT_MODULES,
    StartResearchRequest,
)
from backend.orchestrator import PipelineOrchestrator

db = AtlasDB()
llm_gateway = LLMGateway()
orchestrator = PipelineOrchestrator(db=db, llm=llm_gateway)


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    seed_atlas_if_empty(db)
    yield


app = FastAPI(
    title="Nosology Atlas API",
    version="0.1.0",
    description="Psychiatric diagnosis mapper and autonomous 6-agent interdisciplinary meta-research platform.",
    lifespan=lifespan,
)

# Restrict CORS to localhost dev ports for local security
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        f"http://localhost:{settings.port}",
        f"http://127.0.0.1:{settings.port}",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health() -> dict[str, Any]:
    diagnoses = db.list_diagnoses()
    researched = sum(1 for d in diagnoses if d.research_status == "researched")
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
            "edges": len(db.list_edges()),
        },
    }


@app.get("/api/atlas")
def get_atlas() -> dict[str, Any]:
    diagnoses = db.list_diagnoses()
    edges = db.list_edges()
    return {
        "diagnoses": [d.model_dump() for d in diagnoses],
        "edges": [e.model_dump() for e in edges],
        "meta": {
            "disciplines": DISCIPLINE_LABELS,
            "report_modules": [{"id": mid, "title": title} for mid, title in REPORT_MODULES],
            "total_diagnoses": len(diagnoses),
            "total_edges": len(edges),
            "researched_count": sum(1 for d in diagnoses if d.research_status == "researched"),
        },
    }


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
    except LLMNotConfiguredError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {
        "diagnosis": node.model_dump(),
        "edges_added": [e.model_dump() for e in edges],
        "cost_usd": tracker.total_cost_usd,
    }


@app.get("/api/diagnoses/{diagnosis_id}")
def get_diagnosis_dossier(diagnosis_id: str, run_id: str | None = None) -> dict[str, Any]:
    node = db.get_diagnosis(diagnosis_id)
    if not node:
        raise HTTPException(status_code=404, detail=f"Diagnosis '{diagnosis_id}' not found.")

    edges = db.list_edges_for_diagnosis(diagnosis_id)
    runs = db.list_runs_for_diagnosis(diagnosis_id)
    target_run_id = run_id or node.latest_run_id

    papers = db.get_papers(target_run_id) if target_run_id else []
    extractions = db.get_extractions(target_run_id) if target_run_id else []
    analysis = db.get_analysis(target_run_id) if target_run_id else None
    report = db.get_report(target_run_id) if target_run_id else None
    audit = db.get_audit(target_run_id) if target_run_id else None

    return {
        "diagnosis": node.model_dump(),
        "edges": [e.model_dump() for e in edges],
        "runs": [r.model_dump() for r in runs[:10]],
        "active_run_id": target_run_id,
        "papers": [p.model_dump() for p in papers],
        "extractions": [e.model_dump() for e in extractions],
        "analysis": analysis.model_dump() if analysis else None,
        "report": report.model_dump() if report else None,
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
    )
    return {"run": run.model_dump()}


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
        candidate = FRONTEND_DIST / full_path
        if full_path and candidate.is_file():
            return FileResponse(str(candidate))
        return FileResponse(str(FRONTEND_DIST / "index.html"))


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
