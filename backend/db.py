"""SQLite database layer with atomic transactions, JSON artifact storage, and graph metrics."""

from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

import networkx as nx

from backend.config import settings
from backend.models import (
    AnalysisArtifact,
    AuditScorecard,
    ComorbidityEdge,
    DiagnosisNode,
    DiagnosisReport,
    NodeMetrics,
    PaperExtraction,
    PaperRecord,
    ResearchRun,
    utc_now_iso,
)


SCHEMA_SQL = """
PRAGMA journal_mode = WAL;
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS diagnoses (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    short_name TEXT NOT NULL,
    aliases_json TEXT NOT NULL DEFAULT '[]',
    cluster TEXT NOT NULL,
    status TEXT NOT NULL,
    dsm5_code TEXT NOT NULL DEFAULT '',
    icd11_code TEXT NOT NULL DEFAULT '',
    hitop_spectrum TEXT NOT NULL DEFAULT '',
    prevalence_12m_pct REAL,
    prevalence_lifetime_pct REAL,
    prevalence_display TEXT NOT NULL DEFAULT '',
    prevalence_rank INTEGER NOT NULL DEFAULT 999,
    prevalence_source TEXT NOT NULL DEFAULT '',
    short_summary TEXT NOT NULL DEFAULT '',
    research_status TEXT NOT NULL DEFAULT 'unresearched',
    latest_run_id TEXT,
    audit_score REAL,
    validity_index REAL,
    controversy_index REAL,
    bps_bio REAL,
    bps_psycho REAL,
    bps_social REAL,
    metrics_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS comorbidities (
    id TEXT PRIMARY KEY,
    source_id TEXT NOT NULL REFERENCES diagnoses(id) ON DELETE CASCADE,
    target_id TEXT NOT NULL REFERENCES diagnoses(id) ON DELETE CASCADE,
    relationship_type TEXT NOT NULL,
    likelihood_score REAL NOT NULL DEFAULT 0.5,
    odds_ratio REAL,
    co_occurrence_pct REAL,
    directionality TEXT NOT NULL DEFAULT 'bidirectional',
    description TEXT NOT NULL DEFAULT '',
    evidence_source TEXT NOT NULL DEFAULT 'baseline_nosology',
    supporting_paper_ids_json TEXT NOT NULL DEFAULT '[]',
    updated_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_comorb_source ON comorbidities(source_id);
CREATE INDEX IF NOT EXISTS idx_comorb_target ON comorbidities(target_id);

CREATE TABLE IF NOT EXISTS research_runs (
    run_id TEXT PRIMARY KEY,
    diagnosis_id TEXT NOT NULL REFERENCES diagnoses(id) ON DELETE CASCADE,
    depth TEXT NOT NULL,
    max_cost_usd REAL NOT NULL,
    status TEXT NOT NULL,
    current_stage TEXT NOT NULL,
    progress_pct INTEGER NOT NULL DEFAULT 0,
    stage_status_json TEXT NOT NULL DEFAULT '{}',
    total_cost_usd REAL NOT NULL DEFAULT 0.0,
    error_message TEXT NOT NULL DEFAULT '',
    started_at TEXT NOT NULL,
    completed_at TEXT
);

CREATE INDEX IF NOT EXISTS idx_runs_diag ON research_runs(diagnosis_id);

CREATE TABLE IF NOT EXISTS papers (
    id TEXT NOT NULL,
    run_id TEXT NOT NULL REFERENCES research_runs(run_id) ON DELETE CASCADE,
    diagnosis_id TEXT NOT NULL REFERENCES diagnoses(id) ON DELETE CASCADE,
    payload_json TEXT NOT NULL,
    PRIMARY KEY (id, run_id)
);

CREATE INDEX IF NOT EXISTS idx_papers_run ON papers(run_id);

CREATE TABLE IF NOT EXISTS paper_extractions (
    paper_id TEXT NOT NULL,
    run_id TEXT NOT NULL REFERENCES research_runs(run_id) ON DELETE CASCADE,
    diagnosis_id TEXT NOT NULL REFERENCES diagnoses(id) ON DELETE CASCADE,
    payload_json TEXT NOT NULL,
    PRIMARY KEY (paper_id, run_id)
);

CREATE INDEX IF NOT EXISTS idx_ext_run ON paper_extractions(run_id);

CREATE TABLE IF NOT EXISTS analysis_artifacts (
    run_id TEXT PRIMARY KEY REFERENCES research_runs(run_id) ON DELETE CASCADE,
    diagnosis_id TEXT NOT NULL REFERENCES diagnoses(id) ON DELETE CASCADE,
    payload_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS reports (
    run_id TEXT PRIMARY KEY REFERENCES research_runs(run_id) ON DELETE CASCADE,
    diagnosis_id TEXT NOT NULL REFERENCES diagnoses(id) ON DELETE CASCADE,
    payload_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS audit_records (
    run_id TEXT PRIMARY KEY REFERENCES research_runs(run_id) ON DELETE CASCADE,
    diagnosis_id TEXT NOT NULL REFERENCES diagnoses(id) ON DELETE CASCADE,
    payload_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS diagnosis_documents (
    diagnosis_id TEXT NOT NULL REFERENCES diagnoses(id) ON DELETE CASCADE,
    doc_type TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'not_generated',
    run_id TEXT NOT NULL DEFAULT '',
    content_md TEXT NOT NULL DEFAULT '',
    payload_json TEXT NOT NULL DEFAULT '{}',
    content_sha256 TEXT NOT NULL DEFAULT '',
    word_count INTEGER NOT NULL DEFAULT 0,
    audit_score REAL,
    audit_grade TEXT,
    updated_at TEXT NOT NULL,
    PRIMARY KEY (diagnosis_id, doc_type)
);

CREATE TABLE IF NOT EXISTS document_audits (
    diagnosis_id TEXT NOT NULL REFERENCES diagnoses(id) ON DELETE CASCADE,
    scope TEXT NOT NULL,
    run_id TEXT NOT NULL DEFAULT '',
    overall_score REAL NOT NULL DEFAULT 0.0,
    grade TEXT NOT NULL DEFAULT 'D',
    payload_json TEXT NOT NULL,
    audited_at TEXT NOT NULL,
    PRIMARY KEY (diagnosis_id, scope)
);
"""


class AtlasDB:
    """Thread-safe SQLite repository for all Nosology Atlas entities."""

    def __init__(self, db_path: Path | None = None) -> None:
        self.db_path = Path(db_path or settings.db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), timeout=30.0, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        conn = self._connect()
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _init_schema(self) -> None:
        with self.transaction() as conn:
            conn.executescript(SCHEMA_SQL)
            # Idempotent additive column migrations for existing Phase 1 / Phase 2 databases
            diag_cols = {r["name"] for r in conn.execute("PRAGMA table_info(diagnoses)").fetchall()}
            if "available_docs_json" not in diag_cols:
                conn.execute("ALTER TABLE diagnoses ADD COLUMN available_docs_json TEXT NOT NULL DEFAULT '{}'")
            if "manifest_sha256" not in diag_cols:
                conn.execute("ALTER TABLE diagnoses ADD COLUMN manifest_sha256 TEXT NOT NULL DEFAULT ''")
            if "interdisciplinary_cohesion" not in diag_cols:
                conn.execute("ALTER TABLE diagnoses ADD COLUMN interdisciplinary_cohesion REAL")
            if "weird_pct" not in diag_cols:
                conn.execute("ALTER TABLE diagnoses ADD COLUMN weird_pct REAL")
            if "paper_count" not in diag_cols:
                conn.execute("ALTER TABLE diagnoses ADD COLUMN paper_count INTEGER NOT NULL DEFAULT 0")
            if "extracted_count" not in diag_cols:
                conn.execute("ALTER TABLE diagnoses ADD COLUMN extracted_count INTEGER NOT NULL DEFAULT 0")
            if "research_depth_score" not in diag_cols:
                conn.execute("ALTER TABLE diagnoses ADD COLUMN research_depth_score REAL")
            if "research_depth_tier" not in diag_cols:
                conn.execute("ALTER TABLE diagnoses ADD COLUMN research_depth_tier TEXT NOT NULL DEFAULT ''")
            run_cols = {r["name"] for r in conn.execute("PRAGMA table_info(research_runs)").fetchall()}
            if "job_type" not in run_cols:
                conn.execute("ALTER TABLE research_runs ADD COLUMN job_type TEXT NOT NULL DEFAULT 'core'")
            if "target_tier" not in run_cols:
                conn.execute("ALTER TABLE research_runs ADD COLUMN target_tier TEXT")
            if "parent_run_id" not in run_cols:
                conn.execute("ALTER TABLE research_runs ADD COLUMN parent_run_id TEXT")

    # ------------------------------------------------------------------
    # Diagnoses
    # ------------------------------------------------------------------

    @staticmethod
    def _row_to_diagnosis(row: sqlite3.Row) -> DiagnosisNode:
        metrics_raw = json.loads(row["metrics_json"] or "{}")
        keys = row.keys()
        avail_raw = row["available_docs_json"] if "available_docs_json" in keys else "{}"
        m_sha = row["manifest_sha256"] if "manifest_sha256" in keys else ""
        return DiagnosisNode(
            id=row["id"],
            name=row["name"],
            short_name=row["short_name"],
            aliases=json.loads(row["aliases_json"] or "[]"),
            cluster=row["cluster"],
            status=row["status"],
            dsm5_code=row["dsm5_code"],
            icd11_code=row["icd11_code"],
            hitop_spectrum=row["hitop_spectrum"],
            prevalence_12m_pct=row["prevalence_12m_pct"],
            prevalence_lifetime_pct=row["prevalence_lifetime_pct"],
            prevalence_display=row["prevalence_display"],
            prevalence_rank=row["prevalence_rank"],
            prevalence_source=row["prevalence_source"],
            short_summary=row["short_summary"],
            research_status=row["research_status"],
            latest_run_id=row["latest_run_id"],
            audit_score=row["audit_score"],
            validity_index=row["validity_index"],
            controversy_index=row["controversy_index"],
            bps_bio=row["bps_bio"],
            bps_psycho=row["bps_psycho"],
            bps_social=row["bps_social"],
            interdisciplinary_cohesion=row["interdisciplinary_cohesion"] if "interdisciplinary_cohesion" in keys else None,
            weird_pct=row["weird_pct"] if "weird_pct" in keys else None,
            paper_count=int(row["paper_count"] or 0) if "paper_count" in keys else 0,
            extracted_count=int(row["extracted_count"] or 0) if "extracted_count" in keys else 0,
            research_depth_score=row["research_depth_score"] if "research_depth_score" in keys else None,
            research_depth_tier=str(row["research_depth_tier"] or "") if "research_depth_tier" in keys else "",
            available_docs=json.loads(avail_raw or "{}"),
            manifest_sha256=m_sha or "",
            metrics=NodeMetrics(**metrics_raw) if metrics_raw else NodeMetrics(),
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    def upsert_diagnosis(self, node: DiagnosisNode) -> None:
        with self.transaction() as conn:
            self._upsert_diagnosis_conn(conn, node)

    def upsert_diagnoses_bulk(self, nodes: list[DiagnosisNode]) -> None:
        with self.transaction() as conn:
            for node in nodes:
                self._upsert_diagnosis_conn(conn, node)

    @staticmethod
    def _upsert_diagnosis_conn(conn: sqlite3.Connection, node: DiagnosisNode) -> None:
        conn.execute(
            """
            INSERT INTO diagnoses (
                id, name, short_name, aliases_json, cluster, status,
                dsm5_code, icd11_code, hitop_spectrum,
                prevalence_12m_pct, prevalence_lifetime_pct, prevalence_display,
                prevalence_rank, prevalence_source, short_summary,
                research_status, latest_run_id, audit_score,
                validity_index, controversy_index, bps_bio, bps_psycho, bps_social,
                metrics_json, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                name = excluded.name,
                short_name = excluded.short_name,
                aliases_json = excluded.aliases_json,
                cluster = excluded.cluster,
                status = excluded.status,
                dsm5_code = excluded.dsm5_code,
                icd11_code = excluded.icd11_code,
                hitop_spectrum = excluded.hitop_spectrum,
                prevalence_12m_pct = excluded.prevalence_12m_pct,
                prevalence_lifetime_pct = excluded.prevalence_lifetime_pct,
                prevalence_display = excluded.prevalence_display,
                prevalence_rank = excluded.prevalence_rank,
                prevalence_source = excluded.prevalence_source,
                short_summary = excluded.short_summary,
                updated_at = excluded.updated_at
            """,
            (
                node.id,
                node.name,
                node.short_name,
                json.dumps(node.aliases),
                node.cluster.value,
                node.status.value,
                node.dsm5_code,
                node.icd11_code,
                node.hitop_spectrum,
                node.prevalence_12m_pct,
                node.prevalence_lifetime_pct,
                node.prevalence_display,
                node.prevalence_rank,
                node.prevalence_source,
                node.short_summary,
                node.research_status,
                node.latest_run_id,
                node.audit_score,
                node.validity_index,
                node.controversy_index,
                node.bps_bio,
                node.bps_psycho,
                node.bps_social,
                node.metrics.model_dump_json(),
                node.created_at,
                node.updated_at,
            ),
        )

    def update_diagnosis_research_state(
        self,
        diagnosis_id: str,
        research_status: str,
        latest_run_id: str | None = None,
        audit_score: float | None = None,
        validity_index: float | None = None,
        controversy_index: float | None = None,
        bps_bio: float | None = None,
        bps_psycho: float | None = None,
        bps_social: float | None = None,
    ) -> None:
        now = utc_now_iso()
        with self.transaction() as conn:
            conn.execute(
                """
                UPDATE diagnoses SET
                    research_status = ?,
                    latest_run_id = COALESCE(?, latest_run_id),
                    audit_score = COALESCE(?, audit_score),
                    validity_index = COALESCE(?, validity_index),
                    controversy_index = COALESCE(?, controversy_index),
                    bps_bio = COALESCE(?, bps_bio),
                    bps_psycho = COALESCE(?, bps_psycho),
                    bps_social = COALESCE(?, bps_social),
                    updated_at = ?
                WHERE id = ?
                """,
                (
                    research_status,
                    latest_run_id,
                    audit_score,
                    validity_index,
                    controversy_index,
                    bps_bio,
                    bps_psycho,
                    bps_social,
                    now,
                    diagnosis_id,
                ),
            )

    def count_diagnoses(self) -> int:
        with self.transaction() as conn:
            row = conn.execute("SELECT COUNT(*) AS c FROM diagnoses").fetchone()
            return int(row["c"])

    def list_diagnoses(self) -> list[DiagnosisNode]:
        with self.transaction() as conn:
            rows = conn.execute(
                "SELECT * FROM diagnoses ORDER BY prevalence_rank ASC, name ASC"
            ).fetchall()
            return [self._row_to_diagnosis(r) for r in rows]

    def get_diagnosis(self, diagnosis_id: str) -> DiagnosisNode | None:
        with self.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM diagnoses WHERE id = ?", (diagnosis_id,)
            ).fetchone()
            return self._row_to_diagnosis(row) if row else None

    def recompute_prevalence_ranks(self) -> None:
        """Rank core diagnoses by prevalence (12m primary, lifetime tiebreak), followed by contested/historical."""
        nodes = self.list_diagnoses()

        def sort_key(n: DiagnosisNode) -> tuple[int, float, float, str]:
            status_bucket = (
                0
                if n.status.value == "core_dsm_icd"
                else (1 if n.status.value == "contested_emerging" else 2)
            )
            p12 = n.prevalence_12m_pct if n.prevalence_12m_pct is not None else -1.0
            plife = n.prevalence_lifetime_pct if n.prevalence_lifetime_pct is not None else -1.0
            return (status_bucket, -p12, -plife, n.name.lower())

        nodes.sort(key=sort_key)
        with self.transaction() as conn:
            for idx, node in enumerate(nodes, start=1):
                conn.execute(
                    "UPDATE diagnoses SET prevalence_rank = ? WHERE id = ?",
                    (idx, node.id),
                )

    # ------------------------------------------------------------------
    # Comorbidities & Graph Metrics
    # ------------------------------------------------------------------

    @staticmethod
    def _row_to_edge(row: sqlite3.Row) -> ComorbidityEdge:
        return ComorbidityEdge(
            id=row["id"],
            source_id=row["source_id"],
            target_id=row["target_id"],
            relationship_type=row["relationship_type"],
            likelihood_score=row["likelihood_score"],
            odds_ratio=row["odds_ratio"],
            co_occurrence_pct=row["co_occurrence_pct"],
            directionality=row["directionality"],
            description=row["description"],
            evidence_source=row["evidence_source"],
            supporting_paper_ids=json.loads(row["supporting_paper_ids_json"] or "[]"),
            updated_at=row["updated_at"],
        )

    def upsert_edge(self, edge: ComorbidityEdge) -> None:
        with self.transaction() as conn:
            self._upsert_edge_conn(conn, edge)

    def upsert_edges_bulk(self, edges: list[ComorbidityEdge]) -> None:
        with self.transaction() as conn:
            for edge in edges:
                self._upsert_edge_conn(conn, edge)

    @staticmethod
    def _upsert_edge_conn(conn: sqlite3.Connection, edge: ComorbidityEdge) -> None:
        conn.execute(
            """
            INSERT INTO comorbidities (
                id, source_id, target_id, relationship_type, likelihood_score,
                odds_ratio, co_occurrence_pct, directionality, description,
                evidence_source, supporting_paper_ids_json, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                likelihood_score = CASE
                    WHEN excluded.evidence_source = 'literature_verified' THEN excluded.likelihood_score
                    WHEN comorbidities.evidence_source = 'literature_verified' THEN comorbidities.likelihood_score
                    ELSE excluded.likelihood_score
                END,
                odds_ratio = COALESCE(excluded.odds_ratio, comorbidities.odds_ratio),
                co_occurrence_pct = COALESCE(excluded.co_occurrence_pct, comorbidities.co_occurrence_pct),
                description = CASE
                    WHEN excluded.description != '' THEN excluded.description
                    ELSE comorbidities.description
                END,
                evidence_source = CASE
                    WHEN comorbidities.evidence_source = 'literature_verified' THEN 'literature_verified'
                    ELSE excluded.evidence_source
                END,
                supporting_paper_ids_json = CASE
                    WHEN excluded.supporting_paper_ids_json != '[]' THEN excluded.supporting_paper_ids_json
                    ELSE comorbidities.supporting_paper_ids_json
                END,
                updated_at = excluded.updated_at
            """,
            (
                edge.id,
                edge.source_id,
                edge.target_id,
                edge.relationship_type.value,
                edge.likelihood_score,
                edge.odds_ratio,
                edge.co_occurrence_pct,
                edge.directionality,
                edge.description,
                edge.evidence_source,
                json.dumps(edge.supporting_paper_ids),
                edge.updated_at,
            ),
        )

    def list_edges(self) -> list[ComorbidityEdge]:
        with self.transaction() as conn:
            rows = conn.execute(
                "SELECT * FROM comorbidities ORDER BY likelihood_score DESC"
            ).fetchall()
            return [self._row_to_edge(r) for r in rows]

    def list_edges_for_diagnosis(self, diagnosis_id: str) -> list[ComorbidityEdge]:
        with self.transaction() as conn:
            rows = conn.execute(
                """
                SELECT * FROM comorbidities
                WHERE source_id = ? OR target_id = ?
                ORDER BY likelihood_score DESC
                """,
                (diagnosis_id, diagnosis_id),
            ).fetchall()
            return [self._row_to_edge(r) for r in rows]

    def recompute_graph_metrics(self) -> None:
        """Compute degree, weighted degree, betweenness centrality, and modularity communities."""
        nodes = self.list_diagnoses()
        edges = self.list_edges()
        g = nx.Graph()
        for n in nodes:
            g.add_node(n.id)
        for e in edges:
            if e.source_id in g and e.target_id in g and e.source_id != e.target_id:
                existing = g.get_edge_data(e.source_id, e.target_id)
                weight = max(e.likelihood_score, existing["weight"] if existing else 0.0)
                g.add_edge(e.source_id, e.target_id, weight=weight)

        betweenness = nx.betweenness_centrality(g, normalized=True) if g.number_of_nodes() > 2 else {}
        communities_map: dict[str, int] = {}
        if g.number_of_edges() > 0:
            try:
                comms = list(nx.algorithms.community.greedy_modularity_communities(g, weight="weight"))
                for idx, comm in enumerate(comms):
                    for nid in comm:
                        communities_map[nid] = idx
            except Exception:
                pass

        with self.transaction() as conn:
            for n in nodes:
                deg = int(g.degree(n.id))
                wdeg = round(float(g.degree(n.id, weight="weight")), 3)
                metrics = NodeMetrics(
                    degree=deg,
                    weighted_degree=wdeg,
                    betweenness=round(float(betweenness.get(n.id, 0.0)), 4),
                    community=communities_map.get(n.id, 0),
                )
                conn.execute(
                    "UPDATE diagnoses SET metrics_json = ? WHERE id = ?",
                    (metrics.model_dump_json(), n.id),
                )

    def shortest_path(self, source_id: str, target_id: str) -> list[str]:
        edges = self.list_edges()
        g = nx.Graph()
        for e in edges:
            g.add_edge(e.source_id, e.target_id, weight=max(0.05, 1.05 - e.likelihood_score))
        if source_id not in g or target_id not in g:
            return []
        try:
            return list(nx.shortest_path(g, source_id, target_id))
        except nx.NetworkXNoPath:
            return []

    # ------------------------------------------------------------------
    # Research Runs & Stage Artifacts
    # ------------------------------------------------------------------

    def save_run(self, run: ResearchRun) -> None:
        with self.transaction() as conn:
            conn.execute(
                """
                INSERT INTO research_runs (
                    run_id, diagnosis_id, depth, max_cost_usd, job_type, target_tier, parent_run_id,
                    status, current_stage, progress_pct, stage_status_json,
                    total_cost_usd, error_message, started_at, completed_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(run_id) DO UPDATE SET
                    status = excluded.status,
                    current_stage = excluded.current_stage,
                    progress_pct = excluded.progress_pct,
                    stage_status_json = excluded.stage_status_json,
                    total_cost_usd = excluded.total_cost_usd,
                    error_message = excluded.error_message,
                    completed_at = excluded.completed_at
                """,
                (
                    run.run_id,
                    run.diagnosis_id,
                    run.depth.value,
                    run.max_cost_usd,
                    run.job_type,
                    run.target_tier.value if run.target_tier else None,
                    run.parent_run_id,
                    run.status,
                    run.current_stage,
                    run.progress_pct,
                    json.dumps(run.stage_status),
                    run.total_cost_usd,
                    run.error_message,
                    run.started_at,
                    run.completed_at,
                ),
            )

    @staticmethod
    def _row_to_run(row: sqlite3.Row) -> ResearchRun:
        keys = row.keys()
        return ResearchRun(
            run_id=row["run_id"],
            diagnosis_id=row["diagnosis_id"],
            depth=row["depth"],
            max_cost_usd=row["max_cost_usd"],
            job_type=row["job_type"] if "job_type" in keys and row["job_type"] else "core",
            target_tier=row["target_tier"] if "target_tier" in keys else None,
            parent_run_id=row["parent_run_id"] if "parent_run_id" in keys else None,
            status=row["status"],
            current_stage=row["current_stage"],
            progress_pct=row["progress_pct"],
            stage_status=json.loads(row["stage_status_json"] or "{}"),
            total_cost_usd=row["total_cost_usd"],
            error_message=row["error_message"],
            started_at=row["started_at"],
            completed_at=row["completed_at"],
        )

    def get_run(self, run_id: str) -> ResearchRun | None:
        with self.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM research_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            return self._row_to_run(row) if row else None

    def list_runs_for_diagnosis(self, diagnosis_id: str) -> list[ResearchRun]:
        with self.transaction() as conn:
            rows = conn.execute(
                "SELECT * FROM research_runs WHERE diagnosis_id = ? ORDER BY started_at DESC",
                (diagnosis_id,),
            ).fetchall()
            return [self._row_to_run(r) for r in rows]

    def mark_interrupted_runs_failed(self, reason: str = "Interrupted by a server restart") -> int:
        """Fail any queued/running jobs left behind after a server crash or restart."""
        now = utc_now_iso()
        with self.transaction() as conn:
            cur = conn.execute(
                """
                UPDATE research_runs
                SET status = 'failed',
                    error_message = CASE WHEN error_message = '' THEN ? ELSE error_message END,
                    completed_at = COALESCE(completed_at, ?)
                WHERE status IN ('queued', 'running')
                """,
                (reason, now),
            )
            return int(cur.rowcount or 0)

    def delete_literature_edges_not_in(self, keep_edge_ids: set[str]) -> int:
        """Remove obsolete literature_verified comorbidity edges whose supporting matches no longer exist."""
        with self.transaction() as conn:
            rows = conn.execute(
                "SELECT id FROM comorbidities WHERE evidence_source = 'literature_verified'"
            ).fetchall()
            to_delete = [r["id"] for r in rows if r["id"] not in keep_edge_ids]
            for eid in to_delete:
                conn.execute("DELETE FROM comorbidities WHERE id = ?", (eid,))
            return len(to_delete)

    def save_papers(self, run_id: str, papers: list[PaperRecord]) -> None:
        with self.transaction() as conn:
            conn.execute("DELETE FROM papers WHERE run_id = ?", (run_id,))
            for p in papers:
                conn.execute(
                    "INSERT INTO papers (id, run_id, diagnosis_id, payload_json) VALUES (?, ?, ?, ?)",
                    (p.id, run_id, p.diagnosis_id, p.model_dump_json()),
                )

    def get_papers(self, run_id: str) -> list[PaperRecord]:
        with self.transaction() as conn:
            rows = conn.execute(
                "SELECT payload_json FROM papers WHERE run_id = ?", (run_id,)
            ).fetchall()
            return [PaperRecord.model_validate_json(r["payload_json"]) for r in rows]

    def save_extractions(self, run_id: str, extractions: list[PaperExtraction]) -> None:
        with self.transaction() as conn:
            conn.execute("DELETE FROM paper_extractions WHERE run_id = ?", (run_id,))
            for ext in extractions:
                conn.execute(
                    "INSERT INTO paper_extractions (paper_id, run_id, diagnosis_id, payload_json) VALUES (?, ?, ?, ?)",
                    (ext.paper_id, run_id, ext.diagnosis_id, ext.model_dump_json()),
                )

    def get_extractions(self, run_id: str) -> list[PaperExtraction]:
        with self.transaction() as conn:
            rows = conn.execute(
                "SELECT payload_json FROM paper_extractions WHERE run_id = ?", (run_id,)
            ).fetchall()
            return [PaperExtraction.model_validate_json(r["payload_json"]) for r in rows]

    def save_analysis(self, analysis: AnalysisArtifact) -> None:
        with self.transaction() as conn:
            conn.execute(
                """
                INSERT INTO analysis_artifacts (run_id, diagnosis_id, payload_json)
                VALUES (?, ?, ?)
                ON CONFLICT(run_id) DO UPDATE SET payload_json = excluded.payload_json
                """,
                (analysis.run_id, analysis.diagnosis_id, analysis.model_dump_json()),
            )

    def get_analysis(self, run_id: str) -> AnalysisArtifact | None:
        with self.transaction() as conn:
            row = conn.execute(
                "SELECT payload_json FROM analysis_artifacts WHERE run_id = ?", (run_id,)
            ).fetchone()
            return AnalysisArtifact.model_validate_json(row["payload_json"]) if row else None

    def save_report(self, report: DiagnosisReport) -> None:
        with self.transaction() as conn:
            conn.execute(
                """
                INSERT INTO reports (run_id, diagnosis_id, payload_json)
                VALUES (?, ?, ?)
                ON CONFLICT(run_id) DO UPDATE SET payload_json = excluded.payload_json
                """,
                (report.run_id, report.diagnosis_id, report.model_dump_json()),
            )

    def get_report(self, run_id: str) -> DiagnosisReport | None:
        with self.transaction() as conn:
            row = conn.execute(
                "SELECT payload_json FROM reports WHERE run_id = ?", (run_id,)
            ).fetchone()
            return DiagnosisReport.model_validate_json(row["payload_json"]) if row else None

    def save_audit(self, audit: AuditScorecard) -> None:
        with self.transaction() as conn:
            conn.execute(
                """
                INSERT INTO audit_records (run_id, diagnosis_id, payload_json)
                VALUES (?, ?, ?)
                ON CONFLICT(run_id) DO UPDATE SET payload_json = excluded.payload_json
                """,
                (audit.run_id, audit.diagnosis_id, audit.model_dump_json()),
            )

    def get_audit(self, run_id: str) -> AuditScorecard | None:
        with self.transaction() as conn:
            row = conn.execute(
                "SELECT payload_json FROM audit_records WHERE run_id = ?", (run_id,)
            ).fetchone()
            return AuditScorecard.model_validate_json(row["payload_json"]) if row else None

    # ------------------------------------------------------------------
    # Phase 2 Per-Document & Scoped Audit Tables + Disk Manifest Sync
    # ------------------------------------------------------------------

    def save_document(
        self,
        *,
        diagnosis_id: str,
        doc_type: str,
        status: str,
        run_id: str = "",
        content_md: str = "",
        payload_json: str = "{}",
        content_sha256: str = "",
        word_count: int = 0,
        audit_score: float | None = None,
        audit_grade: str | None = None,
    ) -> None:
        now = utc_now_iso()
        with self.transaction() as conn:
            conn.execute(
                """
                INSERT INTO diagnosis_documents (
                    diagnosis_id, doc_type, status, run_id, content_md, payload_json,
                    content_sha256, word_count, audit_score, audit_grade, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(diagnosis_id, doc_type) DO UPDATE SET
                    status = excluded.status,
                    run_id = CASE WHEN excluded.run_id != '' THEN excluded.run_id ELSE diagnosis_documents.run_id END,
                    content_md = CASE WHEN excluded.content_md != '' THEN excluded.content_md ELSE diagnosis_documents.content_md END,
                    payload_json = CASE WHEN excluded.payload_json != '{}' THEN excluded.payload_json ELSE diagnosis_documents.payload_json END,
                    content_sha256 = CASE WHEN excluded.content_sha256 != '' THEN excluded.content_sha256 ELSE diagnosis_documents.content_sha256 END,
                    word_count = CASE WHEN excluded.word_count > 0 THEN excluded.word_count ELSE diagnosis_documents.word_count END,
                    audit_score = COALESCE(excluded.audit_score, diagnosis_documents.audit_score),
                    audit_grade = COALESCE(excluded.audit_grade, diagnosis_documents.audit_grade),
                    updated_at = excluded.updated_at
                """,
                (
                    diagnosis_id,
                    doc_type,
                    status,
                    run_id,
                    content_md,
                    payload_json,
                    content_sha256,
                    word_count,
                    audit_score,
                    audit_grade,
                    now,
                ),
            )

    def get_document(self, diagnosis_id: str, doc_type: str) -> dict[str, object] | None:
        with self.transaction() as conn:
            row = conn.execute(
                "SELECT * FROM diagnosis_documents WHERE diagnosis_id = ? AND doc_type = ?",
                (diagnosis_id, doc_type),
            ).fetchone()
            return dict(row) if row else None

    def list_documents_for_diagnosis(self, diagnosis_id: str) -> dict[str, dict[str, object]]:
        with self.transaction() as conn:
            rows = conn.execute(
                "SELECT * FROM diagnosis_documents WHERE diagnosis_id = ?",
                (diagnosis_id,),
            ).fetchall()
            return {r["doc_type"]: dict(r) for r in rows}

    def save_scoped_audit(self, diagnosis_id: str, scope: str, audit: AuditScorecard) -> None:
        with self.transaction() as conn:
            conn.execute(
                """
                INSERT INTO document_audits (
                    diagnosis_id, scope, run_id, overall_score, grade, payload_json, audited_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(diagnosis_id, scope) DO UPDATE SET
                    run_id = excluded.run_id,
                    overall_score = excluded.overall_score,
                    grade = excluded.grade,
                    payload_json = excluded.payload_json,
                    audited_at = excluded.audited_at
                """,
                (
                    diagnosis_id,
                    scope,
                    audit.run_id,
                    audit.overall_score,
                    audit.grade,
                    audit.model_dump_json(),
                    audit.audited_at,
                ),
            )

    def get_scoped_audits(self, diagnosis_id: str) -> dict[str, AuditScorecard]:
        with self.transaction() as conn:
            rows = conn.execute(
                "SELECT scope, payload_json FROM document_audits WHERE diagnosis_id = ?",
                (diagnosis_id,),
            ).fetchall()
            return {r["scope"]: AuditScorecard.model_validate_json(r["payload_json"]) for r in rows}

    def update_diagnosis_manifest_state(
        self,
        *,
        diagnosis_id: str,
        available_docs: dict[str, str],
        manifest_sha256: str,
        research_status: str | None = None,
        latest_run_id: str | None = None,
        audit_score: float | None = None,
        validity_index: float | None = None,
        controversy_index: float | None = None,
        bps_bio: float | None = None,
        bps_psycho: float | None = None,
        bps_social: float | None = None,
        interdisciplinary_cohesion: float | None = None,
        weird_pct: float | None = None,
        paper_count: int | None = None,
        extracted_count: int | None = None,
        research_depth_score: float | None = None,
        research_depth_tier: str | None = None,
        clear_missing_scores: bool = False,
    ) -> None:
        now = utc_now_iso()
        score_clause = (
            """
                    validity_index = ?,
                    controversy_index = ?,
                    bps_bio = ?,
                    bps_psycho = ?,
                    bps_social = ?,
            """
            if clear_missing_scores
            else """
                    validity_index = COALESCE(?, validity_index),
                    controversy_index = COALESCE(?, controversy_index),
                    bps_bio = COALESCE(?, bps_bio),
                    bps_psycho = COALESCE(?, bps_psycho),
                    bps_social = COALESCE(?, bps_social),
            """
        )
        with self.transaction() as conn:
            conn.execute(
                f"""
                UPDATE diagnoses SET
                    available_docs_json = ?,
                    manifest_sha256 = ?,
                    research_status = COALESCE(?, research_status),
                    latest_run_id = COALESCE(?, latest_run_id),
                    audit_score = COALESCE(?, audit_score),
                    {score_clause}
                    interdisciplinary_cohesion = COALESCE(?, interdisciplinary_cohesion),
                    weird_pct = COALESCE(?, weird_pct),
                    paper_count = COALESCE(?, paper_count),
                    extracted_count = COALESCE(?, extracted_count),
                    research_depth_score = COALESCE(?, research_depth_score),
                    research_depth_tier = COALESCE(?, research_depth_tier),
                    updated_at = ?
                WHERE id = ?
                """,
                (
                    json.dumps(available_docs),
                    manifest_sha256,
                    research_status,
                    latest_run_id,
                    audit_score,
                    validity_index,
                    controversy_index,
                    bps_bio,
                    bps_psycho,
                    bps_social,
                    interdisciplinary_cohesion,
                    weird_pct,
                    paper_count,
                    extracted_count,
                    research_depth_score,
                    research_depth_tier,
                    now,
                    diagnosis_id,
                ),
            )

    def sync_dossiers_from_disk(self, store: object) -> int:
        """SHA-256 incremental startup sync: imports any new or updated `data/dossiers/<slug>/` folder into SQLite."""
        from backend.storage.dossier_store import DossierStore

        assert isinstance(store, DossierStore)
        synced = 0
        for slug in store.list_slugs():
            node = self.get_diagnosis(slug)
            if not node:
                saved_node = store.read_node_metadata(slug)
                if saved_node:
                    self.upsert_diagnosis(saved_node)
                    node = saved_node
                else:
                    continue
            manifest = store.read_manifest(slug)
            if not manifest:
                continue
            # Also re-sync if Phase 3 columns (paper_count/cohesion) haven't been backfilled yet
            needs_phase3_backfill = (manifest.paper_count > 0 and node.paper_count == 0) or (
                manifest.research_depth_score is not None and node.research_depth_score is None
            )
            if (
                node.manifest_sha256
                and node.manifest_sha256 == manifest.manifest_sha256
                and not needs_phase3_backfill
            ):
                continue

            run_id = manifest.run_id or f"disk_{slug[:12]}"
            existing_run = self.get_run(run_id)
            if not existing_run:
                self.save_run(
                    ResearchRun(
                        run_id=run_id,
                        diagnosis_id=slug,
                        job_type="ingest",
                        status="completed",
                        current_stage="completed",
                        progress_pct=100,
                        started_at=manifest.updated_at,
                        completed_at=manifest.updated_at,
                    )
                )

            # Bibliography
            bib = store.read_bibliography(slug)
            bib_paper_count = manifest.paper_count
            bib_extracted_count = manifest.extracted_count
            if bib:
                papers, exts, bib_md = bib
                bib_paper_count = len(papers)
                bib_extracted_count = len(exts)
                self.save_papers(run_id, papers)
                self.save_extractions(run_id, exts)
                entry = manifest.documents.get("bibliography")
                self.save_document(
                    diagnosis_id=slug,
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

            # Analysis
            an = store.read_analysis(slug)
            an_weird_pct = manifest.weird_pct
            an_cohesion = manifest.interdisciplinary_cohesion
            an_depth_score = manifest.research_depth_score
            an_depth_tier = manifest.research_depth_tier
            if an:
                analysis, verified_edges, an_md, prelim = an
                if an_weird_pct is None and analysis.weird_analysis:
                    an_weird_pct = analysis.weird_analysis.get("weird_pct")
                if an_cohesion is None:
                    an_cohesion = analysis.citation_matrix.cross_discipline_index
                if an_depth_score is None and analysis.research_depth is not None:
                    an_depth_score = analysis.research_depth.score
                    an_depth_tier = analysis.research_depth.tier
                self.save_analysis(analysis.model_copy(update={"run_id": run_id}))
                if verified_edges:
                    self.upsert_edges_bulk(verified_edges)
                entry = manifest.documents.get("analysis")
                self.save_document(
                    diagnosis_id=slug,
                    doc_type="analysis",
                    status=entry.status if entry else ("preliminary" if prelim else "ready"),
                    run_id=run_id,
                    content_md=an_md,
                    payload_json=analysis.model_dump_json(),
                    content_sha256=entry.sha256 if entry else "",
                    word_count=entry.word_count if entry else 0,
                )

            # Main Executive Hub
            hub_res = store.read_core_hub(slug)
            if hub_res:
                hub, main_md = hub_res
                entry = manifest.documents.get("main")
                self.save_document(
                    diagnosis_id=slug,
                    doc_type="main",
                    status=entry.status if entry else "ready",
                    run_id=run_id,
                    content_md=main_md,
                    payload_json=hub.model_dump_json(),
                    content_sha256=entry.sha256 if entry else "",
                    word_count=entry.word_count if entry else 0,
                    audit_score=entry.audit_score if entry else manifest.audit_score,
                    audit_grade=entry.audit_grade if entry else manifest.audit_grade,
                )

            # On-demand Reading-Level Tiers
            for tier_key in ("novice", "intermediate", "expert"):
                tr_res = store.read_tier(slug, tier_key)
                if tr_res:
                    t_rep, t_md = tr_res
                    entry = manifest.documents.get(tier_key)
                    self.save_document(
                        diagnosis_id=slug,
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

            # Scoped Audits
            aud = store.read_audit(slug)
            if aud:
                if aud.base:
                    self.save_audit(aud.base.model_copy(update={"run_id": run_id}))
                    self.save_scoped_audit(slug, "base", aud.base)
                for scope_key, sc in aud.tiers.items():
                    self.save_scoped_audit(slug, scope_key, sc)

            avail_map = {k: v.status for k, v in manifest.documents.items()}
            r_status = "researched" if manifest.research_level in ("core_hub", "complete_with_tiers") else "unresearched"
            self.update_diagnosis_manifest_state(
                diagnosis_id=slug,
                available_docs=avail_map,
                manifest_sha256=manifest.manifest_sha256,
                research_status=r_status,
                latest_run_id=run_id if r_status == "researched" else None,
                audit_score=manifest.audit_score,
                validity_index=manifest.validity_index,
                controversy_index=manifest.controversy_index,
                bps_bio=manifest.bps_overall.bio if manifest.bps_overall else None,
                bps_psycho=manifest.bps_overall.psycho if manifest.bps_overall else None,
                bps_social=manifest.bps_overall.social if manifest.bps_overall else None,
                interdisciplinary_cohesion=an_cohesion,
                weird_pct=an_weird_pct,
                paper_count=bib_paper_count,
                extracted_count=bib_extracted_count,
                research_depth_score=an_depth_score,
                research_depth_tier=an_depth_tier,
                clear_missing_scores=True,
            )
            synced += 1

        if synced > 0:
            self.recompute_graph_metrics()
        return synced
