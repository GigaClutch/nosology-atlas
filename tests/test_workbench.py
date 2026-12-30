"""Tests for the scheduled 5-hour dual-agent workbench (`backend/workbench.py`)."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import Any

import pytest

from backend.config import settings
from backend.db import AtlasDB
from backend.models import (
    DiagnosticCluster,
    DiagnosisNode,
    DiagnosisStatus,
    PaperRecord,
    REPORT_MODULES,
)
from backend.storage.dossier_store import DossierStore
from backend.workbench import (
    PROMPT_FILES,
    WORKBENCH_DIR,
    advance_workbench,
    init_workbench,
    workbench_status,
)


def _sample_node(slug: str = "test_condition") -> DiagnosisNode:
    return DiagnosisNode(
        id=slug,
        name="Test Condition",
        short_name="Test Condition",
        aliases=["Test Disorder"],
        status=DiagnosisStatus.CORE_DSM_ICD,
        cluster=DiagnosticCluster.ANXIETY,
        dsm5_code="F41.9",
        icd11_code="6B0Z",
        hitop_spectrum="Internalizing",
        prevalence_pct=2.1,
        prevalence_display="~2.1% lifetime",
        prevalence_rank=99,
        short_summary="Synthetic test condition for isolated workbench state-machine testing.",
        search_terms=["test condition", "test disorder"],
    )


def _sample_papers(slug: str = "test_condition") -> list[PaperRecord]:
    return [
        PaperRecord(
            id="P-1111111111",
            diagnosis_id=slug,
            run_id="seed_test",
            title="Clinical validity of Test Condition across psychiatric cohorts",
            authors=["Smith, A.", "Jones, B."],
            year=2021,
            venue="Journal of Psychiatric Research",
            primary_discipline="psychiatry",
            retrieval_track="core_biomedical",
            study_type_hint="meta_analysis",
            canonical_design="meta_analysis",
            citation_count=90,
            abstract=(
                "Across 14 clinical cohorts (N = 2,400), Test Condition showed consistent diagnostic reliability "
                "and distinct functional impairment relative to general anxiety disorders."
            ),
            text_depth="abstract_only",
        ),
        PaperRecord(
            id="P-2222222222",
            diagnosis_id=slug,
            run_id="seed_test",
            title="Cognitive behavioral mechanisms and therapy outcomes in Test Condition",
            authors=["Lee, C."],
            year=2022,
            venue="Behaviour Research and Therapy",
            primary_discipline="clinical_psychology",
            retrieval_track="core_biomedical",
            study_type_hint="rct",
            canonical_design="rct",
            citation_count=65,
            abstract=(
                "In a randomized controlled trial (n = 180), structured cognitive behavioral therapy reduced "
                "Test Condition severity substantially compared with waitlist controls."
            ),
            text_depth="abstract_only",
        ),
        PaperRecord(
            id="P-3333333333",
            diagnosis_id=slug,
            run_id="seed_test",
            title="Population epidemiology and socioeconomic correlates of Test Condition",
            authors=["Patel, R."],
            year=2020,
            venue="Social Psychiatry and Psychiatric Epidemiology",
            primary_discipline="epidemiology",
            retrieval_track="social_epidemiology",
            study_type_hint="epidemiological_cohort",
            canonical_design="epidemiological_cohort",
            citation_count=55,
            abstract=(
                "A nationally representative population survey (n = 5,100) estimated 2.1% prevalence of "
                "Test Condition with elevated burden under economic precarity."
            ),
            text_depth="abstract_only",
        ),
        PaperRecord(
            id="P-4444444444",
            diagnosis_id=slug,
            run_id="seed_test",
            title="Neuroimaging correlates of threat processing in Test Condition",
            authors=["Chen, M."],
            year=2023,
            venue="Biological Psychiatry",
            primary_discipline="neuroscience",
            retrieval_track="core_biomedical",
            study_type_hint="neuroimaging",
            canonical_design="neuroimaging",
            citation_count=40,
            abstract=(
                "Task-based fMRI in 64 participants revealed heightened anterior cingulate activation during "
                "uncertainty monitoring in Test Condition relative to matched controls."
            ),
            text_depth="abstract_only",
        ),
    ]


def _make_valid_hub(paper_ids: list[str], *, model_used: str = "claude-workbench", revision_count: int = 0) -> dict[str, Any]:
    p1, p2, p3, p4, p5 = paper_ids[:5]
    return {
        "model_used": model_used,
        "revision_count": revision_count,
        "overview_md": (
            f"Across surveyed literature on Test Condition, clinical reliability [{p1}] and randomized CBT "
            f"efficacy [{p2}] anchor mainstream psychiatric and psychological accounts, while neuroimaging [{p4}] "
            f"explores anterior cingulate circuitry. Population data highlight socioeconomic burden [{p3}], "
            f"and philosophy of psychiatry questions construct boundaries and looping effects [{p5}]. "
            "Corpus-derived validity and controversy indices are interpreted strictly alongside deep-extracted denominators."
        ),
        "key_takeaways": [
            {
                "dimension_id": dim_id,
                "takeaway": f"Evidence on {dim_id} draws on clinical [{p1}], psychological [{p2}], epidemiological [{p3}], and philosophical [{p5}] findings.",
                "citations": [p1, p2, p3, p5],
            }
            for dim_id, _ in REPORT_MODULES
        ],
        "discipline_perspectives": [
            {
                "discipline": "psychiatry",
                "framing": f"Frames Test Condition as a reliable clinical syndrome [{p1}].",
                "primary_methods": "Clinical cohorts and diagnostic meta-analyses.",
                "blind_spots": "Can underplay socioeconomic and normative context.",
                "key_citations": [p1],
            },
            {
                "discipline": "clinical_psychology",
                "framing": f"Emphasizes cognitive-behavioral mechanisms and CBT response [{p2}].",
                "primary_methods": "Randomized psychotherapy trials.",
                "blind_spots": "Limited attention to structural social determinants.",
                "key_citations": [p2],
            },
            {
                "discipline": "epidemiology",
                "framing": f"Maps population prevalence and economic correlates [{p3}].",
                "primary_methods": "Population surveys.",
                "blind_spots": "Survey thresholds do not capture lived meaning.",
                "key_citations": [p3],
            },
            {
                "discipline": "philosophy_of_psychiatry",
                "framing": f"Interrogates natural-kind assumptions and value-laden diagnostic boundaries [{p5}].",
                "primary_methods": "Conceptual and epistemic analysis.",
                "blind_spots": "Rarely paired with clinical outcome data.",
                "key_citations": [p5],
            },
        ],
        "theory_comparisons": [
            {
                "theory_name": "Mainstream Clinical-CBT Model",
                "tier": "mainstream_consensus",
                "core_claim": f"Treats Test Condition as a valid syndrome responsive to CBT [{p1}] [{p2}].",
                "evidence_status": "Supported by cohort reliability and RCT data.",
                "mainstream_response": "Adopted as the primary clinical standard.",
                "citations": [p1, p2],
            },
            {
                "theory_name": "Interactive Kind Critique",
                "tier": "heterodox_minority",
                "core_claim": f"Argues diagnostic boundaries partly reflect normative looping effects [{p5}].",
                "evidence_status": "Conceptually influential with sparse empirical testing.",
                "mainstream_response": "Acknowledged in nosology theory but rarely operationalized clinically.",
                "citations": [p5],
            },
        ],
    }


def _make_audit(
    paper_ids: list[str],
    *,
    has_unsupported: bool = False,
    score: float = 88.0,
) -> dict[str, Any]:
    verdicts = ["unsupported"] + ["supported"] * 5 if has_unsupported else ["supported"] * 6
    dims = [
        "validity_state_of_research",
        "controversy_fault_lines",
        "biopsychosocial_balance",
        "treatment_landscape",
        "cross_cultural_demographic",
        "mainstream_vs_fringe",
    ]
    return {
        "claim_spot_checks": [
            {
                "module_id": dims[i],
                "claim": f"Checked claim {i + 1} for {dims[i]}.",
                "cited_paper_id": paper_ids[i % len(paper_ids)],
                "verdict": verdicts[i],
                "note": "Mismatch flagged for single-pass repair." if verdicts[i] == "unsupported" else "Verified against digest.",
            }
            for i in range(6)
        ],
        "disciplinary_balance_score": score,
        "disciplinary_balance_note": "All four broad epistemic approaches are weighed transparently.",
        "fringe_fairness_score": score,
        "fringe_fairness_note": "Heterodox critique is presented charitably without false equivalence.",
        "tier_consistency_score": score,
        "tier_consistency_note": "All quantitative claims match Agent 5 computed analytics.",
        "flagged_caveats": ["FIX: resolve unsupported claim in validity_state_of_research."] if has_unsupported else ["Small corpus size."],
        "limitations": ["Synthetic unit test corpus."],
    }


# ---------------------------------------------------------------------------
# 1. Live Committed Workbench Integrity Check
# ---------------------------------------------------------------------------


def test_committed_workbench_structure_and_ownership() -> None:
    assert (WORKBENCH_DIR / "README.md").exists()
    assert (WORKBENCH_DIR / "CLAUDE_INSTRUCTIONS.md").exists()
    assert (WORKBENCH_DIR / "GEMINI_INSTRUCTIONS.md").exists()
    assert (WORKBENCH_DIR / "QUEUE.json").exists()
    assert (WORKBENCH_DIR / "QUEUE.md").exists()
    assert (WORKBENCH_DIR / "outputs" / ".gitkeep").exists()
    assert (WORKBENCH_DIR / "logs" / "claude_log.md").exists()
    assert (WORKBENCH_DIR / "logs" / "gemini_log.md").exists()
    for fname in PROMPT_FILES:
        p = WORKBENCH_DIR / "prompts" / fname
        assert p.exists(), f"Missing workbench prompt copy: {fname}"
        assert "to_review" not in p.read_text(encoding="utf-8")

    queue = json.loads((WORKBENCH_DIR / "QUEUE.json").read_text(encoding="utf-8"))
    items = queue["items"]
    assert len(items) == 71

    # No already-published Wave 1 / complete_with_tiers / hoarding_disorder hubs in the queue
    slugs = {it["slug"] for it in items}
    for already_live in ("major_depressive_disorder", "adhd", "complex_ptsd", "hoarding_disorder", "schizophrenia"):
        assert already_live not in slugs

    # Strict 50/50 alternating ownership & cross-model audit independence
    claude_n = sum(1 for it in items if it["author_model"] == "claude")
    gemini_n = sum(1 for it in items if it["author_model"] == "gemini")
    assert abs(claude_n - gemini_n) <= 1
    assert claude_n == 36 and gemini_n == 35

    from backend.workbench import AUDITOR_STAGES, AUTHOR_STAGES, TERMINAL_STAGES

    valid_stages = AUTHOR_STAGES | AUDITOR_STAGES | TERMINAL_STAGES
    for it in items:
        assert it["author_model"] in ("claude", "gemini")
        assert it["auditor_model"] in ("claude", "gemini")
        assert it["author_model"] != it["auditor_model"]
        st_name = it["stage"]
        assert st_name in valid_stages
        if st_name in AUTHOR_STAGES:
            assert it["assigned_to"] == it["author_model"]
        elif st_name in AUDITOR_STAGES:
            assert it["assigned_to"] == it["auditor_model"]
        else:
            assert it["assigned_to"] == "none"
        if it.get("packet_file"):
            pkt = WORKBENCH_DIR / it["packet_file"]
            assert pkt.exists(), f"Missing packet for {it['slug']}: {it['packet_file']}"
            assert "to_review" not in pkt.read_text(encoding="utf-8")

    st = workbench_status(WORKBENCH_DIR)
    assert st["summary"]["total_items"] == 71
    assert sum(st["summary"]["by_stage"].values()) == 71


# ---------------------------------------------------------------------------
# 2. Full End-to-End Isolated State Machine (Scout -> Extract -> Synth -> Audit -> Repair -> Re-Audit -> Publish)
# ---------------------------------------------------------------------------


def test_workbench_full_state_machine_and_repair_loop(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(settings, "cache_dir", tmp_path / "cache")
    db = AtlasDB(db_path=tmp_path / "atlas.db")
    store = DossierStore(root_dir=tmp_path / "dossiers")
    wb_dir = tmp_path / "workbench"

    slug = "test_condition"
    node = _sample_node(slug)
    db.upsert_diagnosis(node)
    seed_papers = _sample_papers(slug)
    store.write_bibliography(node=node, run_id="seed_test", papers=seed_papers, extractions=[], preliminary=True)

    # Init workbench
    init_res = init_workbench(db, store, workbench_dir=wb_dir, reset_queue=True, include_slugs=[slug])
    assert init_res["total_queued"] == 1
    assert init_res["claude_authored"] == 1
    assert (wb_dir / "packets" / slug / "00_scout_packet.md").exists()

    # Fake offline scout verifier that merges 1 philosophical landmark into staging
    scout_pid = "P-5555555555"

    async def fake_scout_verifier(
        _db: AtlasDB,
        staging_store: DossierStore,
        s: str,
        scout_items: list[dict[str, Any]],
    ) -> dict[str, Any]:
        assert len(scout_items) == 1
        bib = staging_store.read_bibliography(s)
        existing = bib[0] if bib else []
        landmark = PaperRecord(
            id=scout_pid,
            diagnosis_id=s,
            run_id="scout_test",
            title="Test Condition as an interactive kind in philosophy of psychiatry",
            authors=["Hacking, I."],
            year=2024,
            venue="Philosophy, Psychiatry, & Psychology",
            primary_discipline="philosophy_of_psychiatry",
            retrieval_track="external_research_scout",
            study_type_hint="philosophical_conceptual",
            canonical_design="philosophical_conceptual",
            citation_count=18,
            relevance_score=95.0,
            relevance_tier="core_primary",
            relevance_reason="Directly analyzes construct boundaries of Test Condition.",
            abstract=(
                "Construct boundaries of Test Condition exemplify interactive looping effects between "
                "diagnostic classification and patient self-understanding."
            ),
            text_depth="abstract_only",
        )
        merged = existing + [landmark]
        staging_store.write_bibliography(node=node, run_id="scout_test", papers=merged, extractions=[], preliminary=True)
        return {
            "slug": s,
            "recommended": 1,
            "added": 1,
            "verified_via_api": 1,
            "skipped_duplicates": 0,
            "new_total_papers": len(merged),
        }

    # Stage 0: Drop .json.txt wrapped in markdown fences to verify format tolerance
    out_dir = wb_dir / "outputs" / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "00_scout.json.txt").write_text(
        "```json\n"
        + json.dumps([{"title": "Test Condition as an interactive kind", "primary_discipline": "philosophy_of_psychiatry"}])
        + "\n```\n",
        encoding="utf-8",
    )

    r1 = asyncio.run(
        advance_workbench(db, store, workbench_dir=wb_dir, scout_verifier=fake_scout_verifier)
    )
    assert not r1["errors"]
    assert r1["advanced"][0]["from"] == "scout" and r1["advanced"][0]["to"] == "extract"
    assert r1["advanced"][0]["scout_landmarks_included"] == 1
    extract_pkt = (wb_dir / "packets" / slug / "01_extract_packet.md").read_text(encoding="utf-8")
    assert scout_pid in extract_pkt

    # Stage 1: Drop extractions with exact verbatim quotes from the 5 abstracts
    all_pids = ["P-1111111111", "P-2222222222", "P-3333333333", "P-4444444444", scout_pid]
    quotes = {
        "P-1111111111": "Test Condition showed consistent diagnostic reliability and distinct functional impairment",
        "P-2222222222": "structured cognitive behavioral therapy reduced Test Condition severity substantially",
        "P-3333333333": "estimated 2.1% prevalence of Test Condition with elevated burden under economic precarity",
        "P-4444444444": "heightened anterior cingulate activation during uncertainty monitoring in Test Condition",
        scout_pid: "Construct boundaries of Test Condition exemplify interactive looping effects",
    }
    discs = {
        "P-1111111111": ("psychiatry", 0.5, 0.3, 0.2, "mainstream_consensus", "meta_analysis", 2400),
        "P-2222222222": ("clinical_psychology", 0.1, 0.8, 0.1, "mainstream_consensus", "rct", 180),
        "P-3333333333": ("epidemiology", 0.2, 0.2, 0.6, "active_debate", "epidemiological_cohort", 5100),
        "P-4444444444": ("neuroscience", 0.8, 0.15, 0.05, "active_debate", "neuroimaging", 64),
        scout_pid: ("philosophy_of_psychiatry", 0.1, 0.3, 0.6, "heterodox_minority", "philosophical_conceptual", None),
    }
    extractions_payload = [
        {
            "paper_id": pid,
            "primary_discipline": discs[pid][0],
            "secondary_disciplines": [],
            "epistemic_tier": discs[pid][4],
            "study_design": discs[pid][5],
            "sample_size": discs[pid][6],
            "population_region": "North America / Europe",
            "bps_bio": discs[pid][1],
            "bps_psycho": discs[pid][2],
            "bps_social": discs[pid][3],
            "validity_stance": "supportive" if pid != scout_pid else "mixed_critical",
            "controversy_themes": ["diagnostic_boundary_overlap"],
            "key_findings": [
                {
                    "dimension": "validity_state_of_research",
                    "claim": quotes[pid],
                    "strength": "strong",
                }
            ],
            "fringe_or_heterodox_theories": [],
            "comorbidity_mentions": [],
            "verbatim_excerpts": [{"quote": quotes[pid], "context": "Primary abstract finding"}],
        }
        for pid in all_pids
    ]
    (out_dir / "01_extractions.json").write_text(json.dumps(extractions_payload), encoding="utf-8")

    r2 = asyncio.run(advance_workbench(db, store, workbench_dir=wb_dir))
    assert not r2["errors"]
    assert r2["advanced"][0]["from"] == "extract" and r2["advanced"][0]["to"] == "synthesize"
    assert r2["advanced"][0]["quote_pass_rate"] == 1.0
    assert (wb_dir / "packets" / slug / "02_synthesis_packet.md").exists()

    # Stage 2: Drop valid hub draft -> should flip ownership from claude -> gemini for Stage 3 audit!
    (out_dir / "02_hub_draft.json").write_text(json.dumps(_make_valid_hub(all_pids)), encoding="utf-8")
    r3 = asyncio.run(advance_workbench(db, store, workbench_dir=wb_dir))
    assert not r3["errors"]
    assert r3["advanced"][0]["from"] == "synthesize" and r3["advanced"][0]["to"] == "audit"
    q_after_s2 = json.loads((wb_dir / "QUEUE.json").read_text(encoding="utf-8"))
    assert q_after_s2["items"][0]["assigned_to"] == "gemini"
    assert (wb_dir / "packets" / slug / "03_audit_packet.md").exists()

    # Stage 3: Independent auditor flags 1 unsupported claim -> MUST route to repair (owned by claude)!
    (out_dir / "03_audit_draft.json").write_text(
        json.dumps(_make_audit(all_pids, has_unsupported=True, score=76.0)),
        encoding="utf-8",
    )
    r4 = asyncio.run(advance_workbench(db, store, workbench_dir=wb_dir))
    assert not r4["errors"]
    assert r4["advanced"][0]["from"] == "audit" and r4["advanced"][0]["to"] == "repair"
    q_after_s3 = json.loads((wb_dir / "QUEUE.json").read_text(encoding="utf-8"))
    assert q_after_s3["items"][0]["assigned_to"] == "claude"
    repair_pkt = (wb_dir / "packets" / slug / "04_repair_packet.md").read_text(encoding="utf-8")
    assert "Mismatch flagged for single-pass repair." in repair_pkt

    # Stage 4: Author repairs hub -> flips back to gemini for re_audit!
    (out_dir / "04_hub_revised.json").write_text(
        json.dumps(_make_valid_hub(all_pids, revision_count=1)),
        encoding="utf-8",
    )
    r5 = asyncio.run(advance_workbench(db, store, workbench_dir=wb_dir))
    assert not r5["errors"]
    assert r5["advanced"][0]["from"] == "repair" and r5["advanced"][0]["to"] == "re_audit"
    q_after_s4 = json.loads((wb_dir / "QUEUE.json").read_text(encoding="utf-8"))
    assert q_after_s4["items"][0]["assigned_to"] == "gemini"
    reaudit_pkt = (wb_dir / "packets" / slug / "05_reaudit_packet.md").read_text(encoding="utf-8")
    assert "Prior Audit Issues To Verify Fixed" in reaudit_pkt

    # Stage 5: Re-audit passes -> auto_publish commits live core_hub into DossierStore!
    (out_dir / "05_audit_revised.json").write_text(
        json.dumps(_make_audit(all_pids, has_unsupported=False, score=90.0)),
        encoding="utf-8",
    )
    r6 = asyncio.run(advance_workbench(db, store, workbench_dir=wb_dir, auto_publish=True))
    assert not r6["errors"]
    assert len(r6["published"]) == 1
    assert r6["summary"]["published"] == 1
    q_final = json.loads((wb_dir / "QUEUE.json").read_text(encoding="utf-8"))
    assert q_final["items"][0]["stage"] == "published"
    assert q_final["items"][0]["assigned_to"] == "none"

    live_manifest = store.read_manifest(slug)
    assert live_manifest is not None
    assert live_manifest.research_level == "core_hub"
    live_audit = store.read_audit(slug)
    assert live_audit is not None and live_audit.base is not None
    assert live_audit.base.models_used["synthesis"] != live_audit.base.models_used["audit"]


# ---------------------------------------------------------------------------
# 3. Mechanical Gate Failure Routing (Synthesize -> Repair on Invalid Citation)
# ---------------------------------------------------------------------------


def test_workbench_routes_invalid_citations_directly_to_repair(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(settings, "cache_dir", tmp_path / "cache")
    db = AtlasDB(db_path=tmp_path / "atlas.db")
    store = DossierStore(root_dir=tmp_path / "dossiers")
    wb_dir = tmp_path / "workbench"

    slug = "test_condition"
    node = _sample_node(slug)
    db.upsert_diagnosis(node)
    papers = _sample_papers(slug)
    store.write_bibliography(node=node, run_id="seed_test", papers=papers, extractions=[], preliminary=True)
    init_workbench(db, store, workbench_dir=wb_dir, reset_queue=True, include_slugs=[slug])

    out_dir = wb_dir / "outputs" / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "00_scout.json").write_text("[]", encoding="utf-8")

    async def noop_verifier(_db: AtlasDB, _st: DossierStore, s: str, _items: list[dict[str, Any]]) -> dict[str, Any]:
        return {"slug": s, "recommended": 0, "added": 0, "verified_via_api": 0, "skipped_duplicates": 0, "new_total_papers": len(papers)}

    asyncio.run(advance_workbench(db, store, workbench_dir=wb_dir, scout_verifier=noop_verifier))

    # Minimal valid extraction for 1 paper
    (out_dir / "01_extractions.json").write_text(
        json.dumps(
            [
                {
                    "paper_id": "P-1111111111",
                    "primary_discipline": "psychiatry",
                    "secondary_disciplines": [],
                    "epistemic_tier": "mainstream_consensus",
                    "study_design": "meta_analysis",
                    "sample_size": 2400,
                    "population_region": "North America",
                    "bps_bio": 0.5,
                    "bps_psycho": 0.3,
                    "bps_social": 0.2,
                    "validity_stance": "supportive",
                    "controversy_themes": [],
                    "key_findings": [{"dimension": "validity_state_of_research", "claim": "Consistent reliability", "strength": "strong"}],
                    "fringe_or_heterodox_theories": [],
                    "comorbidity_mentions": [],
                    "verbatim_excerpts": [
                        {
                            "quote": "Test Condition showed consistent diagnostic reliability and distinct functional impairment",
                            "context": "Reliability finding",
                        }
                    ],
                }
            ]
        ),
        encoding="utf-8",
    )
    asyncio.run(advance_workbench(db, store, workbench_dir=wb_dir))

    # Hub draft containing a hallucinated citation ID [P-DEADBEEF99]
    bad_hub = _make_valid_hub(["P-1111111111", "P-2222222222", "P-3333333333", "P-4444444444", "P-DEADBEEF99"])
    (out_dir / "02_hub_draft.json").write_text(json.dumps(bad_hub), encoding="utf-8")

    res = asyncio.run(advance_workbench(db, store, workbench_dir=wb_dir))
    assert not res["errors"]
    assert res["advanced"][0]["from"] == "synthesize"
    assert res["advanced"][0]["to"] == "repair"
    assert "P-DEADBEEF99" in res["advanced"][0]["invalid_citation_ids"]
    repair_pkt = (wb_dir / "packets" / slug / "04_repair_packet.md").read_text(encoding="utf-8")
    assert "P-DEADBEEF99" in repair_pkt
