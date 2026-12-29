"""End-to-end tests for Agent 6 audit gates, auto-repair, full 6-agent pipeline, API, and static export."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, TypeVar

import pytest
from fastapi.testclient import TestClient
from pydantic import BaseModel

from backend.agents.audit import run_mechanical_audit
from backend.agents.nosology import seed_atlas_if_empty
from backend.db import AtlasDB
from backend.export_static import export_static_site
from backend.llm.gateway import CostTracker
from backend.models import (
    AnalysisArtifact,
    BPSBreakdown,
    CitationMatrixData,
    DiagnosisReport,
    Discipline,
    EpistemicTier,
    PaperExtraction,
    PaperRecord,
    REPORT_MODULES,
    ReportModuleContent,
    ResearchDepth,
    TieredSummary,
    VerbatimExcerpt,
)
from backend.orchestrator import PipelineOrchestrator

T = TypeVar("T", bound=BaseModel)


class StubOpenAlex:
    async def search_works(self, query: str, **kwargs: Any) -> list[dict[str, Any]]:
        return [
            {
                "id": "https://openalex.org/W1001",
                "doi": "https://doi.org/10.1000/test.1",
                "ids": {"pmid": "https://pubmed.ncbi.nlm.nih.gov/11111"},
                "title": "Meta-Analysis of ADHD Construct Validity and Diagnostic Heterogeneity",
                "publication_year": 2023,
                "cited_by_count": 320,
                "open_access": {"is_oa": True, "oa_url": "https://example.org/1"},
                "primary_location": {"source": {"display_name": "World Psychiatry"}},
                "authorships": [{"author": {"display_name": "A. Researcher"}, "countries": ["US"]}],
                "primary_topic": {"display_name": "Psychiatry", "field": {"display_name": "Medicine"}},
                "topics": [],
                "abstract_inverted_index": {
                    "ADHD": [0], "shows": [1], "high": [2], "heritability": [3], "alongside": [4],
                    "substantial": [5], "diagnostic": [6], "heterogeneity": [7], "across": [8], "cohorts.": [9],
                },
                "referenced_works": ["https://openalex.org/W1002"],
            },
            {
                "id": "https://openalex.org/W1002",
                "doi": "https://doi.org/10.1000/test.2",
                "ids": {},
                "title": "Neurodiversity, Philosophy of Psychiatry, and Looping Effects in ADHD",
                "publication_year": 2022,
                "cited_by_count": 145,
                "open_access": {"is_oa": True, "oa_url": "https://example.org/2"},
                "primary_location": {"source": {"display_name": "Philosophy, Psychiatry, & Psychology"}},
                "authorships": [{"author": {"display_name": "B. Philosopher"}, "countries": ["GB"]}],
                "primary_topic": {"display_name": "Philosophy of Psychiatry", "field": {"display_name": "Philosophy"}},
                "topics": [],
                "abstract_inverted_index": {
                    "Neurodiversity": [0], "frameworks": [1], "challenge": [2], "deficit-only": [3],
                    "nosology": [4], "and": [5], "highlight": [6], "environmental": [7], "mismatch": [8], "mechanisms.": [9],
                },
                "referenced_works": ["https://openalex.org/W1001"],
            },
        ]

    async def fetch_publication_years_histogram(self, term: str) -> dict[int, int]:
        return {1995: 300, 2005: 900, 2015: 2200, 2023: 4100}

    async def resolve_work_disciplines(self, openalex_ids: list[str], max_ids: int = 250) -> dict[str, str]:
        return {"W1001": Discipline.PSYCHIATRY.value, "W1002": Discipline.PHILOSOPHY_OF_PSYCHIATRY.value}


class StubEPMC:
    async def search(self, query: str, **kwargs: Any) -> list[dict[str, Any]]:
        return []

    async def lookup_pmcid_by_doi(self, doi: str) -> str:
        return ""

    async def fetch_full_text(self, pmcid: str, max_chars: int = 18000) -> str:
        return ""


class StubLLMGateway:
    """Deterministic mock LLM exercising all 6 agents + injecting one invalid citation to verify auto-repair."""

    def __init__(self, inject_bad_citation_once: bool = True) -> None:
        self.inject_bad_citation_once = inject_bad_citation_once
        self.injected = False
        self.valid_paper_ids: list[str] = []

    async def complete_json(
        self,
        *,
        system: str,
        prompt: str,
        schema: type[T],
        role: str = "synthesis",
        stage: str = "general",
        tracker: CostTracker | None = None,
        **kwargs: Any,
    ) -> tuple[T, str]:
        if tracker:
            tracker.record(stage=stage, model="mock-claude-sonnet", cost_usd=0.01, cached=False)

        name = schema.__name__
        if name == "QueryExpansion":
            return schema.model_validate({
                "heterodox_and_fringe_terms": ["hunter farmer hypothesis", "overdiagnosis"],
                "historical_terms": ["minimal brain dysfunction"],
                "philosophical_terms": ["neurodiversity natural kind"],
            }), "mock-haiku"

        if name == "RawExtractionPayload":
            # Pull the Paper ID from prompt
            for line in prompt.splitlines():
                if line.startswith("Paper ID:"):
                    pid = line.split(":", 1)[1].strip()
                    if pid not in self.valid_paper_ids:
                        self.valid_paper_ids.append(pid)
            is_phil = "Neurodiversity" in prompt
            quote = (
                "Neurodiversity frameworks challenge deficit-only nosology and highlight environmental mismatch"
                if is_phil
                else "ADHD shows high heritability alongside substantial diagnostic heterogeneity across cohorts."
            )
            return schema.model_validate({
                "primary_discipline": "philosophy_of_psychiatry" if is_phil else "psychiatry",
                "secondary_disciplines": ["lived_experience_critical"] if is_phil else ["neuroscience_genetics"],
                "epistemic_tier": "heterodox_minority" if is_phil else "mainstream_consensus",
                "study_design": "philosophical_conceptual" if is_phil else "meta_analysis",
                "sample_size": None if is_phil else 45000,
                "population_region": "Europe" if is_phil else "North America",
                "bps_bio": 0.2 if is_phil else 0.65,
                "bps_psycho": 0.3 if is_phil else 0.25,
                "bps_social": 0.5 if is_phil else 0.10,
                "validity_stance": "mixed_critical" if is_phil else "supportive",
                "controversy_themes": ["deficit_framing", "overdiagnosis"],
                "key_findings": [
                    {
                        "dimension": "validity_state_of_research",
                        "claim": "Strong heritability coexists with marked clinical heterogeneity.",
                        "strength": "strong",
                    }
                ],
                "fringe_or_heterodox_theories": [
                    {
                        "theory_name": "Neurodiversity Paradigm",
                        "tier": "heterodox_minority",
                        "summary": "Frames ADHD traits as cognitive variation interacting with rigid environments.",
                        "evidence_assessment": "Strong sociological grounding; debated on severe impairment.",
                    }
                ],
                "comorbidity_mentions": [
                    {"condition_name": "Autism Spectrum Disorder", "odds_ratio": 8.1, "co_occurrence_pct": 41.0, "note": "High overlap."}
                ],
                "verbatim_excerpts": [{"quote": quote, "context": "Core abstract claim"}],
            }), "mock-haiku"

        if name == "ExecutiveSummaryOutput":
            cid = self.valid_paper_ids[0] if self.valid_paper_ids else "P-0000000000"
            return schema.model_validate({
                "executive_summary": {
                    "novice": f"ADHD is a widely studied condition involving attention and executive regulation [{cid}]. Researchers agree it is real while actively debating its boundaries.",
                    "intermediate": f"Contemporary ADHD research spans genetics, cognitive psychology, and neurodiversity critiques [{cid}], balancing strong twin heritability with environmental framing.",
                    "expert": f"Nosological validity in ADHD exhibits high familial loading alongside substantial phenotypic heterogeneity and cross-disciplinary divergence between biomedical and philosophical accounts [{cid}].",
                }
            }), "mock-sonnet"

        if name in ("ModuleBatchOutput", "ProseBatchOutput", "InterfaceAndFringeBatchOutput"):
            cid = self.valid_paper_ids[0] if self.valid_paper_ids else "P-0000000000"
            mods = []
            for mid, title in REPORT_MODULES:
                if f"`{mid}`" not in prompt:
                    continue
                use_cid = cid
                if (
                    self.inject_bad_citation_once
                    and not self.injected
                    and mid == "validity_state_of_research"
                    and stage == "agent4_synthesis"
                ):
                    use_cid = "P-FAKE999999"
                    self.injected = True
                mods.append({
                    "module_id": mid,
                    "title": title,
                    "summary_takeaway": f"Evidence on {title.lower()} reflects active interdisciplinary dialogue.",
                    "novice_md": f"In everyday terms, {title.lower()} asks how scientists evaluate what ADHD is and how different environments shape it [{use_cid}]. Researchers continue refining these ideas.",
                    "intermediate_md": f"Across clinical and social sciences, {title.lower()} highlights key methodological tensions and empirical findings [{use_cid}]. Multiple frameworks contribute distinct insights.",
                    "expert_md": f"Within contemporary psychiatric nosology, {title.lower()} reveals structural tensions across DSM-5-TR, ICD-11, HiTOP, and philosophy of psychiatry [{use_cid}]. Rigorous longitudinal replication remains essential.",
                    "key_citations": [use_cid],
                    "discipline_perspectives": (
                        [
                            {
                                "discipline": "psychiatry",
                                "framing": f"Neurodevelopmental disorder with validated clinical criteria [{use_cid}].",
                                "primary_methods": "Clinical trials, epidemiology",
                                "blind_spots": "Less focus on institutional schooling norms",
                                "key_citations": [use_cid],
                            }
                        ]
                        if mid == "interdisciplinary_interfaces"
                        else []
                    ),
                    "theory_comparisons": (
                        [
                            {
                                "theory_name": "Neurodevelopmental Executive Model",
                                "tier": "mainstream_consensus",
                                "core_claim": "Heritable differences in frontostriatal executive and reward regulation.",
                                "evidence_status": "Strong meta-analytic and genetic support.",
                                "mainstream_response": "Current clinical consensus backbone.",
                                "citations": [use_cid],
                            },
                            {
                                "theory_name": "Hunter-Farmer Evolutionary Hypothesis",
                                "tier": "fringe_or_discredited",
                                "core_claim": "ADHD traits evolved specifically as foraging adaptations.",
                                "evidence_status": "Speculative; lacks direct paleogenetic falsification.",
                                "mainstream_response": "Viewed as an evocative metaphor rather than proven evolutionary biology.",
                                "citations": [use_cid],
                            },
                        ]
                        if mid == "mainstream_vs_fringe"
                        else []
                    ),
                })
            return schema.model_validate({"modules": mods}), "mock-sonnet"

        if name == "_RawCoreHubOutput":
            cid = self.valid_paper_ids[0] if self.valid_paper_ids else "P-0000000000"
            use_cid = cid
            if self.inject_bad_citation_once and not self.injected and stage == "agent4_core_hub":
                use_cid = "P-FAKE999999"
                self.injected = True
            takeaways = [
                {
                    "dimension_id": mid,
                    "title": title,
                    "takeaway": f"Evidence on {title.lower()} reflects active interdisciplinary dialogue [{use_cid if mid == 'validity_state_of_research' else cid}].",
                    "citations": [use_cid if mid == "validity_state_of_research" else cid],
                }
                for mid, title in REPORT_MODULES
            ]
            return schema.model_validate({
                "overview_md": (
                    f"ADHD is among the most extensively studied neurodevelopmental constructs across psychiatry, "
                    f"psychology, neuroscience, and philosophy of psychiatry [{use_cid}]. High familial heritability "
                    f"coexists with marked clinical heterogeneity and contested boundaries across cultures and educational settings [{cid}]."
                ),
                "key_takeaways": takeaways,
                "discipline_perspectives": [
                    {
                        "discipline": "psychiatry",
                        "framing": f"Neurodevelopmental disorder with validated clinical criteria [{cid}].",
                        "primary_methods": "Clinical trials, epidemiology",
                        "blind_spots": "Less focus on institutional schooling norms",
                        "key_citations": [cid],
                    },
                    {
                        "discipline": "philosophy_of_psychiatry",
                        "framing": f"Contested diagnostic kind shaped by looping effects [{cid}].",
                        "primary_methods": "Conceptual analysis",
                        "blind_spots": "Limited clinical trial integration",
                        "key_citations": [cid],
                    },
                ],
                "theory_comparisons": [
                    {
                        "theory_name": "Neurodevelopmental Executive Model",
                        "tier": "mainstream_consensus",
                        "core_claim": "Heritable differences in frontostriatal executive and reward regulation.",
                        "evidence_status": "Strong meta-analytic and genetic support.",
                        "mainstream_response": "Current clinical consensus backbone.",
                        "citations": [cid],
                    },
                    {
                        "theory_name": "Hunter-Farmer Evolutionary Hypothesis",
                        "tier": "fringe_or_discredited",
                        "core_claim": "ADHD traits evolved specifically as foraging adaptations.",
                        "evidence_status": "Speculative; lacks direct paleogenetic falsification.",
                        "mainstream_response": "Viewed as an evocative metaphor rather than proven evolutionary biology.",
                        "citations": [cid],
                    },
                ],
            }), "mock-sonnet"

        if name == "_TierBatchOutput":
            cid = self.valid_paper_ids[0] if self.valid_paper_ids else "P-0000000000"
            mods = []
            for mid, title in REPORT_MODULES:
                if f"`{mid}`" not in prompt:
                    continue
                mods.append({
                    "module_id": mid,
                    "title": title,
                    "summary_takeaway": f"Calibrated summary for {title.lower()} [{cid}].",
                    "body_md": (
                        f"This dedicated reader-level explanation examines {title.lower()} in clear, well-grounded detail [{cid}]. "
                        "It weighs biomedical heritability alongside environmental, psychological, and philosophical perspectives "
                        "while preserving key methodological uncertainties and corpus limitations."
                    ),
                    "key_citations": [cid],
                })
            include_exec = "Also write `executive_summary_md`" in prompt
            return schema.model_validate({
                "executive_summary_md": (
                    f"In clear everyday language, ADHD reflects real differences in attention and executive regulation [{cid}], "
                    "while researchers continue debating where typical variation ends and clinical impairment begins."
                ) if include_exec else "",
                "modules": mods,
            }), "mock-sonnet"

        if name == "RawEpistemicAudit":
            cid = self.valid_paper_ids[0] if self.valid_paper_ids else "P-0000000000"
            return schema.model_validate({
                "claim_spot_checks": [
                    {
                        "module_id": "validity_state_of_research",
                        "claim": "Strong heritability coexists with marked clinical heterogeneity.",
                        "cited_paper_id": cid,
                        "verdict": "supported",
                        "note": "Directly matches extracted abstract findings.",
                    }
                ],
                "disciplinary_balance_score": 86.0,
                "disciplinary_balance_note": "Balanced biomedical and philosophical coverage.",
                "fringe_fairness_score": 88.0,
                "fringe_fairness_note": "Separates consensus from speculative evolutionary claims cleanly.",
                "tier_consistency_score": 90.0,
                "tier_consistency_note": "Preserves caveats and uncertainties across reading levels.",
                "flagged_caveats": [],
                "limitations": ["Small synthetic test corpus."],
            }), "mock-audit"

        raise AssertionError(f"Unhandled schema in stub: {name}")


@pytest.mark.asyncio
async def test_full_six_agent_pipeline_with_auto_repair_and_static_export(tmp_path: Path) -> None:
    from backend.models import ReaderLevel

    db = AtlasDB(tmp_path / "e2e.db")
    seed_atlas_if_empty(db)
    llm = StubLLMGateway(inject_bad_citation_once=True)
    orch = PipelineOrchestrator(db=db, llm=llm)  # type: ignore[arg-type]

    # 1. Default Phase 2 Core Hub run (tiers NOT generated by default!)
    run = await orch.execute_sync(
        diagnosis_id="adhd",
        depth=ResearchDepth.STANDARD,
        max_cost_usd=2.0,
        openalex=StubOpenAlex(),  # type: ignore[arg-type]
        epmc=StubEPMC(),  # type: ignore[arg-type]
    )

    assert run.status == "completed"
    assert run.progress_pct == 100
    assert run.job_type == "core"

    manifest = orch.store.read_manifest("adhd")
    assert manifest is not None
    assert manifest.research_level == "core_hub"
    assert manifest.documents["main"].status == "ready"
    assert manifest.documents["bibliography"].status == "ready"
    assert manifest.documents["analysis"].status == "ready"
    assert manifest.documents["novice"].status == "not_generated"
    assert manifest.documents["intermediate"].status == "not_generated"
    assert manifest.documents["expert"].status == "not_generated"

    hub_res = orch.store.read_core_hub("adhd")
    audit = db.get_audit(run.run_id)
    analysis = db.get_analysis(run.run_id)
    papers = db.get_papers(run.run_id)
    assert hub_res is not None and len(hub_res[0].key_takeaways) == 11
    assert audit is not None
    assert analysis is not None
    assert len(papers) == 2

    # Confirm the injected P-FAKE999999 triggered bounded Core Hub auto-repair and was resolved!
    assert audit.auto_repaired is True
    assert hub_res[0].revision_count == 1
    assert audit.mechanical.invalid_citation_ids == []
    assert audit.mechanical.citation_pass_rate == 1.0
    assert audit.mechanical.quote_pass_rate == 1.0
    assert audit.overall_score >= 85.0

    # Confirm diagnosis node was updated atomically with available_docs
    adhd = db.get_diagnosis("adhd")
    assert adhd is not None
    assert adhd.research_status == "researched"
    assert adhd.latest_run_id == run.run_id
    assert adhd.available_docs.get("main") == "ready"
    assert adhd.available_docs.get("novice") == "not_generated"

    # 2. On-demand single-tier generation (Novice only, reusing stored corpus!)
    tier_run = await orch.execute_tier_sync(diagnosis_id="adhd", tier=ReaderLevel.NOVICE, max_cost_usd=1.0)
    assert tier_run.status == "completed"
    assert tier_run.job_type == "tier"
    assert tier_run.target_tier == ReaderLevel.NOVICE
    assert tier_run.parent_run_id == run.run_id

    manifest2 = orch.store.read_manifest("adhd")
    assert manifest2 is not None
    assert manifest2.research_level == "complete_with_tiers"
    assert manifest2.documents["novice"].status == "ready"
    assert manifest2.documents["intermediate"].status == "not_generated"
    assert manifest2.documents["expert"].status == "not_generated"

    tier_res = orch.store.read_tier("adhd", "novice")
    assert tier_res is not None and len(tier_res[0].modules) == 11

    # 3. Verify split static export produces per-page JSON + raw .md without leaking ungenerated tiers
    export_dir = tmp_path / "static-out"
    res = export_static_site(db=db, store=orch.store, out_dir=export_dir, build_frontend=False)
    assert res["researched_dossiers"] == 1
    atlas_json = json.loads((export_dir / "static-data" / "atlas.json").read_text(encoding="utf-8"))
    assert atlas_json["meta"]["researched_count"] == 1

    adhd_dir = export_dir / "static-data" / "dossiers" / "adhd"
    assert (adhd_dir / "manifest.json").exists()
    assert (adhd_dir / "main.json").exists()
    assert (adhd_dir / "main.md").exists()
    assert (adhd_dir / "bibliography.json").exists()
    assert (adhd_dir / "bibliography.md").exists()
    assert (adhd_dir / "analysis.json").exists()
    assert (adhd_dir / "novice.json").exists()
    assert (adhd_dir / "novice.md").exists()
    assert not (adhd_dir / "intermediate.json").exists()
    assert not (adhd_dir / "expert.json").exists()

    main_bundle = json.loads((adhd_dir / "main.json").read_text(encoding="utf-8"))
    assert main_bundle["audit_base"]["auto_repaired"] is True
    assert len(main_bundle["hub"]["key_takeaways"]) == 11


def test_mechanical_audit_catches_invalid_citations() -> None:
    paper = PaperRecord(id="P-REAL123456", diagnosis_id="adhd", run_id="r1", title="Real Paper")
    ext = PaperExtraction(
        paper_id="P-REAL123456",
        diagnosis_id="adhd",
        run_id="r1",
        verbatim_excerpts=[VerbatimExcerpt(quote="Verified quote text here over 30 chars", verified=True)],
    )
    analysis = AnalysisArtifact(
        diagnosis_id="adhd",
        run_id="r1",
        discipline_counts={"psychiatry": 3},
        citation_matrix=CitationMatrixData(disciplines=["psychiatry"], matrix=[[1.0]], raw_counts=[[1]]),
        bps_overall=BPSBreakdown(bio=0.5, psycho=0.3, social=0.2),
    )
    report = DiagnosisReport(
        diagnosis_id="adhd",
        run_id="r1",
        executive_summary=TieredSummary(novice="Ok [P-REAL123456]", intermediate="Ok", expert="Ok [P-GHOST00001]"),
        validity_index=60.0,
        controversy_index=70.0,
        bps_overall=BPSBreakdown(bio=0.5, psycho=0.3, social=0.2),
        interdisciplinary_cohesion=40.0,
        modules=[
            ReportModuleContent(
                module_id="validity_state_of_research",
                title="Validity",
                summary_takeaway="Summary",
                novice_md="A" * 100 + " [P-FAKE123456]",
                intermediate_md="B" * 120,
                expert_md="C" * 140,
                key_citations=["P-REAL123456"],
            )
        ],
    )
    checks, repair = run_mechanical_audit(report=report, papers=[paper], extractions=[ext], analysis=analysis)
    assert "P-FAKE123456" in checks.invalid_citation_ids
    assert "P-GHOST00001" in checks.invalid_citation_ids
    assert "executive_summary" in repair  # Bug #6 fix verified!
    assert "validity_state_of_research" in repair
    assert not checks.all_modules_present


def test_fastapi_endpoints() -> None:
    from backend.server import app

    with TestClient(app, base_url="http://localhost") as client:
        h = client.get("/api/health")
        assert h.status_code == 200
        assert h.json()["status"] == "ok"

        atlas = client.get("/api/atlas")
        assert atlas.status_code == 200
        data = atlas.json()
        assert len(data["diagnoses"]) >= 90
        assert len(data["edges"]) >= 180

        path = client.get("/api/path", params={"source": "adhd", "target": "major_depressive_disorder"})
        assert path.status_code == 200
        assert path.json()["found"] is True

        # Legacy dossier route
        mdd = client.get("/api/diagnoses/major_depressive_disorder")
        assert mdd.status_code == 200
        assert mdd.json()["diagnosis"]["id"] == "major_depressive_disorder"

        # Phase 2 split per-document endpoints
        mf = client.get("/api/diagnoses/major_depressive_disorder/manifest")
        assert mf.status_code == 200
        assert mf.json()["manifest"]["diagnosis_id"] == "major_depressive_disorder"

        for page in ("main", "bibliography", "analysis", "novice", "intermediate", "expert", "audit"):
            resp = client.get(f"/api/diagnoses/major_depressive_disorder/pages/{page}")
            assert resp.status_code == 200
            assert resp.json()["page_type"] == page

        # Ungenerated diagnosis tier returns 200 with status=not_generated (not 404)
        unres = client.get("/api/diagnoses/insomnia_disorder/pages/novice")
        assert unres.status_code == 200
        assert unres.json()["status"] == "not_generated"
        assert unres.json()["report"] is None

