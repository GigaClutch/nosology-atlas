"""Agent 1: Nosology & Prevalence Mapper.

Responsibilities:
1. Seeds and ranks the canonical psychiatric & mental health diagnosis catalog ordered by prevalence
   (core DSM-5-TR / ICD-11 diagnoses + flagged contested/emerging & historical constructs).
2. Builds the baseline comorbidity and nosology relationship network with quantitative likelihoods.
3. Supports live LLM-driven expansion so users can add any new diagnosis/construct from the UI
   and automatically link it into the prevalence ranking and comorbidity graph.
"""

from __future__ import annotations

import re
from typing import Literal

from pydantic import BaseModel, Field

from backend.agents.nosology_seed_data import SEED_DIAGNOSES, SEED_EDGES
from backend.db import AtlasDB
from backend.llm.gateway import CostTracker, LLMGateway
from backend.models import (
    ComorbidityEdge,
    DiagnosisNode,
    DiagnosisStatus,
    DiagnosticCluster,
    RelationshipType,
)


def slugify_id(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
    return slug[:64] or "custom_condition"


def make_edge_id(source_id: str, target_id: str, rel_type: str) -> str:
    a, b = sorted([source_id, target_id])
    if rel_type in ("HISTORICAL_PREDECESSOR", "SUBTYPE_OF"):
        return f"{source_id}__{rel_type.lower()}__{target_id}"
    return f"{a}__{rel_type.lower()}__{b}"


def seed_atlas_if_empty(
    db: AtlasDB,
    force: bool = False,
    include_bundled: bool | None = None,
    sync_disk: bool | None = None,
) -> dict[str, int]:
    """Populate the database with Agent 1's prevalence-ranked baseline catalog and sync disk dossiers."""
    import os
    from backend.storage.dossier_store import DossierStore

    should_sync = (not bool(os.environ.get("PYTEST_CURRENT_TEST"))) if sync_disk is None else sync_disk
    existing_count = db.count_diagnoses()
    if existing_count > 0 and not force:
        disk_synced = db.sync_dossiers_from_disk(DossierStore()) if should_sync else 0
        return {
            "diagnoses": existing_count,
            "edges": len(db.list_edges()),
            "disk_synced": disk_synced,
            "seeded": 0,
        }

    nodes: list[DiagnosisNode] = []
    valid_ids: set[str] = set()
    for raw in SEED_DIAGNOSES:
        node = DiagnosisNode(
            id=raw["id"],
            name=raw["name"],
            short_name=raw["short_name"],
            aliases=raw.get("aliases", []),
            cluster=DiagnosticCluster(raw["cluster"]),
            status=DiagnosisStatus(raw["status"]),
            dsm5_code=raw.get("dsm5_code", ""),
            icd11_code=raw.get("icd11_code", ""),
            hitop_spectrum=raw.get("hitop_spectrum", ""),
            prevalence_12m_pct=raw.get("prevalence_12m_pct"),
            prevalence_lifetime_pct=raw.get("prevalence_lifetime_pct"),
            prevalence_display=raw.get("prevalence_display", ""),
            prevalence_source=raw.get("prevalence_source", ""),
            short_summary=raw.get("short_summary", ""),
        )
        nodes.append(node)
        valid_ids.add(node.id)

    db.upsert_diagnoses_bulk(nodes)

    edges: list[ComorbidityEdge] = []
    for src, tgt, rel_type, likelihood, odds_ratio, co_pct, desc in SEED_EDGES:
        if src not in valid_ids or tgt not in valid_ids or src == tgt:
            continue
        edges.append(
            ComorbidityEdge(
                id=make_edge_id(src, tgt, rel_type),
                source_id=src,
                target_id=tgt,
                relationship_type=RelationshipType(rel_type),
                likelihood_score=likelihood,
                odds_ratio=odds_ratio,
                co_occurrence_pct=co_pct,
                directionality="source_to_target"
                if rel_type in ("HISTORICAL_PREDECESSOR", "SUBTYPE_OF")
                else "bidirectional",
                description=desc,
                evidence_source="baseline_nosology",
            )
        )

    db.upsert_edges_bulk(edges)
    db.recompute_prevalence_ranks()
    disk_synced = db.sync_dossiers_from_disk(DossierStore()) if should_sync else 0
    should_bundle = (not bool(os.environ.get("PYTEST_CURRENT_TEST"))) if include_bundled is None else include_bundled
    bundled = load_bundled_dossiers(db) if (should_bundle and disk_synced == 0) else 0
    db.recompute_graph_metrics()
    return {
        "diagnoses": len(nodes),
        "edges": len(edges),
        "disk_synced": disk_synced,
        "bundled_dossiers": bundled,
        "seeded": 1,
    }


def load_bundled_dossiers(db: AtlasDB) -> int:
    """Import any bundled pilot dossier snapshots from data/pilot_dossiers/ without overwriting live runs."""
    import json
    from backend.config import ROOT_DIR
    from backend.models import (
        AnalysisArtifact,
        AuditScorecard,
        DiagnosisReport,
        PaperExtraction,
        PaperRecord,
        ResearchRun,
    )

    pilot_dir = ROOT_DIR / "data" / "pilot_dossiers"
    if not pilot_dir.exists():
        return 0

    loaded = 0
    for jf in sorted(pilot_dir.glob("*.json")):
        try:
            payload = json.loads(jf.read_text(encoding="utf-8"))
            diag_id = payload["diagnosis_id"]
            node = db.get_diagnosis(diag_id)
            if not node or node.latest_run_id:
                continue
            run = ResearchRun.model_validate(payload["run"])
            papers = [PaperRecord.model_validate(p) for p in payload.get("papers", [])]
            extractions = [PaperExtraction.model_validate(e) for e in payload.get("extractions", [])]
            analysis = AnalysisArtifact.model_validate(payload["analysis"])
            report = DiagnosisReport.model_validate(payload["report"])
            audit = AuditScorecard.model_validate(payload["audit"])
            extra_edges = [ComorbidityEdge.model_validate(ed) for ed in payload.get("verified_edges", [])]

            db.save_run(run)
            db.save_papers(run.run_id, papers)
            db.save_extractions(run.run_id, extractions)
            db.save_analysis(analysis)
            db.save_report(report)
            db.save_audit(audit)
            if extra_edges:
                db.upsert_edges_bulk(extra_edges)
            db.update_diagnosis_research_state(
                diagnosis_id=diag_id,
                research_status="researched",
                latest_run_id=run.run_id,
                audit_score=audit.overall_score,
                validity_index=analysis.validity_index,
                controversy_index=analysis.controversy_index,
                bps_bio=analysis.bps_overall.bio if analysis.bps_overall else None,
                bps_psycho=analysis.bps_overall.psycho if analysis.bps_overall else None,
                bps_social=analysis.bps_overall.social if analysis.bps_overall else None,
            )
            loaded += 1
        except Exception:
            continue
    return loaded


# ---------------------------------------------------------------------------
# Live Agent 1 Expansion (Add any custom / emerging / historical condition)
# ---------------------------------------------------------------------------


class ProposedEdge(BaseModel):
    target_id: str
    relationship_type: RelationshipType = RelationshipType.COMORBID_WITH
    likelihood_score: float = Field(ge=0.1, le=1.0, default=0.6)
    odds_ratio: float | None = None
    co_occurrence_pct: float | None = None
    description: str = ""


class ProposedDiagnosisPayload(BaseModel):
    name: str
    short_name: str
    aliases: list[str] = Field(default_factory=list)
    cluster: DiagnosticCluster
    status: DiagnosisStatus
    dsm5_code: str = ""
    icd11_code: str = ""
    hitop_spectrum: str = ""
    prevalence_12m_pct: float | None = None
    prevalence_lifetime_pct: float | None = None
    prevalence_display: str = ""
    prevalence_source: str = ""
    short_summary: str
    links: list[ProposedEdge] = Field(default_factory=list)


NOSOLOGY_SYSTEM_PROMPT = """You are Agent 1 (Nosology & Prevalence Mapper) for Nosology Atlas, a scholarly interdisciplinary map of psychiatric diagnoses, mental health conditions, contested constructs, and historical diagnostic categories.

Your job is to classify a requested diagnosis or construct accurately using DSM-5-TR, ICD-11, HiTOP, and global psychiatric epidemiology (WHO / GBD / WMH surveys), and link it to relevant existing nodes in the atlas with realistic comorbidity likelihoods and nosological relationships.

Guidelines:
- Classify status honestly: `core_dsm_icd` if formally recognized in DSM-5-TR and/or ICD-11; `contested_emerging` if debated, Section III, ICD-11-only disputed, or non-DSM community/clinical construct; `historical` if retired or superseded.
- Provide honest prevalence estimates; use null for numeric percentages if unstandardized or historical, and explain clearly in `prevalence_display`.
- Only reference `target_id` values from the provided existing atlas catalog.
- Provide 4 to 8 highest-signal edges (comorbidities, symptom overlaps, differential boundaries, spectrum links, or historical links)."""


async def expand_catalog_with_agent(
    *,
    db: AtlasDB,
    llm: LLMGateway,
    name: str,
    notes: str = "",
    tracker: CostTracker | None = None,
) -> tuple[DiagnosisNode, list[ComorbidityEdge]]:
    """Use Agent 1 to classify a new diagnosis/construct and link it into the atlas."""
    existing = db.list_diagnoses()
    existing_ids = {n.id for n in existing}
    catalog_summary = "\n".join(
        f"- {n.id}: {n.name} [{n.cluster.value}, {n.status.value}]" for n in existing
    )

    prompt = (
        f"Requested condition / construct: {name}\n"
        f"User notes (optional): {notes or 'None'}\n\n"
        f"Valid clusters: {[c.value for c in DiagnosticCluster]}\n"
        f"Valid statuses: {[s.value for s in DiagnosisStatus]}\n"
        f"Valid relationship_types: {[r.value for r in RelationshipType]}\n\n"
        f"Existing atlas nodes (choose target_id strictly from these):\n{catalog_summary}\n\n"
        "Return a JSON object with keys: name, short_name, aliases, cluster, status, dsm5_code, "
        "icd11_code, hitop_spectrum, prevalence_12m_pct, prevalence_lifetime_pct, prevalence_display, "
        "prevalence_source, short_summary, links (list of {target_id, relationship_type, "
        "likelihood_score, odds_ratio, co_occurrence_pct, description})."
    )

    payload, _model = await llm.complete_json(
        system=NOSOLOGY_SYSTEM_PROMPT,
        prompt=prompt,
        schema=ProposedDiagnosisPayload,
        role="synthesis",
        stage="agent1_nosology",
        max_tokens=2000,
        prompt_version="nos-v1",
        tracker=tracker,
    )

    node_id = slugify_id(payload.name)
    node = DiagnosisNode(
        id=node_id,
        name=payload.name,
        short_name=payload.short_name,
        aliases=payload.aliases,
        cluster=payload.cluster,
        status=payload.status,
        dsm5_code=payload.dsm5_code,
        icd11_code=payload.icd11_code,
        hitop_spectrum=payload.hitop_spectrum,
        prevalence_12m_pct=payload.prevalence_12m_pct,
        prevalence_lifetime_pct=payload.prevalence_lifetime_pct,
        prevalence_display=payload.prevalence_display,
        prevalence_source=payload.prevalence_source,
        short_summary=payload.short_summary,
    )
    db.upsert_diagnosis(node)

    created_edges: list[ComorbidityEdge] = []
    for link in payload.links:
        if link.target_id not in existing_ids or link.target_id == node_id:
            continue
        edge = ComorbidityEdge(
            id=make_edge_id(node_id, link.target_id, link.relationship_type.value),
            source_id=node_id,
            target_id=link.target_id,
            relationship_type=link.relationship_type,
            likelihood_score=link.likelihood_score,
            odds_ratio=link.odds_ratio,
            co_occurrence_pct=link.co_occurrence_pct,
            directionality="source_to_target"
            if link.relationship_type.value in ("HISTORICAL_PREDECESSOR", "SUBTYPE_OF")
            else "bidirectional",
            description=link.description,
            evidence_source="baseline_nosology",
        )
        created_edges.append(edge)

    db.upsert_edges_bulk(created_edges)
    db.recompute_prevalence_ranks()
    db.recompute_graph_metrics()
    refreshed = db.get_diagnosis(node_id) or node
    return refreshed, created_edges
