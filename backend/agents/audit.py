"""Agent 6: Independent Audit & Epistemic QA Agent.

Replaces blocking human review queues with transparent, two-layer automated auditing:
- Layer 1 (Mechanical): deterministic verification of 100% of citation IDs, verbatim quote match rates,
  module/tier completeness, disciplinary coverage, and full-text vs. abstract transparency.
- Layer 2 (Epistemic): independent LLM verifier checking claim-to-source fidelity, disciplinary
  balance, mainstream-vs.-fringe fairness, and Novice/Intermediate/Expert epistemic consistency.

Can request up to one bounded targeted auto-repair pass from Agent 4 if critical citation or
evidence errors are detected.
"""

from __future__ import annotations

import json
import re
from typing import Any, Callable

from pydantic import BaseModel, Field, model_validator

from backend.llm.gateway import CostTracker, LLMGateway
from backend.models import (
    AnalysisArtifact,
    AuditScorecard,
    ClaimSpotCheck,
    CoreHubReport,
    DiagnosisNode,
    DiagnosisReport,
    DISCIPLINE_LABELS,
    EpistemicAuditChecks,
    MechanicalAuditChecks,
    PaperExtraction,
    PaperRecord,
    REPORT_MODULE_IDS,
    TierReport,
)

CITATION_PATTERN = re.compile(r"\[(P-[A-Z0-9]{6,16})\]")


def extract_citation_ids(text: str) -> list[str]:
    return CITATION_PATTERN.findall(text or "")


def _grade_for_score(score: float) -> str:
    if score >= 88.0:
        return "A"
    if score >= 75.0:
        return "B"
    if score >= 60.0:
        return "C"
    return "D"


def run_mechanical_audit(
    *,
    report: DiagnosisReport,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
) -> tuple[MechanicalAuditChecks, list[str]]:
    """Run 100% deterministic integrity checks on the legacy 3-tier DiagnosisReport and corpus.

    Returns `(MechanicalAuditChecks, list_of_module_ids_with_invalid_citations)`.
    """
    valid_ids = {p.id for p in papers}
    all_cited: list[str] = []
    invalid_ids: set[str] = set()
    modules_needing_fix: set[str] = set()

    # Check executive summary citations (Bug #6 fix: flag executive_summary for repair if invalid!)
    for tier_txt in (
        report.executive_summary.novice,
        report.executive_summary.intermediate,
        report.executive_summary.expert,
    ):
        for cid in extract_citation_ids(tier_txt):
            all_cited.append(cid)
            if cid not in valid_ids:
                invalid_ids.add(cid)
                modules_needing_fix.add("executive_summary")

    # Check all modules
    present_mod_ids: set[str] = set()
    all_tiers_ok = True
    for mod in report.modules:
        present_mod_ids.add(mod.module_id)
        if not (
            len(mod.novice_md.strip()) >= 80
            and len(mod.intermediate_md.strip()) >= 100
            and len(mod.expert_md.strip()) >= 120
        ):
            all_tiers_ok = False
            modules_needing_fix.add(mod.module_id)

        mod_citations = list(mod.key_citations)
        for text_blob in (mod.novice_md, mod.intermediate_md, mod.expert_md, mod.summary_takeaway):
            mod_citations.extend(extract_citation_ids(text_blob))
        for dp in mod.discipline_perspectives:
            mod_citations.extend(dp.key_citations)
            mod_citations.extend(extract_citation_ids(dp.framing))
            mod_citations.extend(extract_citation_ids(dp.blind_spots))
        for tc in mod.theory_comparisons:
            mod_citations.extend(tc.citations)
            mod_citations.extend(extract_citation_ids(tc.core_claim))
            mod_citations.extend(extract_citation_ids(tc.mainstream_response))

        for raw_cid in mod_citations:
            cid = raw_cid.strip().strip("[]")
            if not cid:
                continue
            all_cited.append(cid)
            if cid not in valid_ids:
                invalid_ids.add(cid)
                modules_needing_fix.add(mod.module_id)

    citations_total = len(all_cited)
    citations_valid = sum(1 for cid in all_cited if cid in valid_ids)
    citation_pass_rate = round(citations_valid / citations_total, 4) if citations_total else 1.0

    # Verbatim quote pass rate across Agent 3 extractions
    quotes_total = sum(len(e.verbatim_excerpts) for e in extractions)
    quotes_verified = sum(1 for e in extractions for q in e.verbatim_excerpts if q.verified)
    quote_pass_rate = round(quotes_verified / quotes_total, 4) if quotes_total else 1.0

    missing_modules = [mid for mid in REPORT_MODULE_IDS if mid not in present_mod_ids]
    missing_disciplines = [
        d for d in DISCIPLINE_LABELS.keys() if analysis.discipline_counts.get(d, 0) < 2
    ]
    disc_covered = len(DISCIPLINE_LABELS) - len(missing_disciplines)

    full_text_ratio = round(
        sum(1 for p in papers if p.text_depth == "full_text") / len(papers), 3
    ) if papers else 0.0

    checks = MechanicalAuditChecks(
        citations_total=citations_total,
        citations_valid=citations_valid,
        invalid_citation_ids=sorted(invalid_ids),
        citation_pass_rate=citation_pass_rate,
        quotes_total=quotes_total,
        quotes_verified=quotes_verified,
        quote_pass_rate=quote_pass_rate,
        all_modules_present=len(missing_modules) == 0,
        missing_modules=missing_modules,
        all_tiers_present=all_tiers_ok,
        disciplinary_coverage_count=disc_covered,
        missing_disciplines=missing_disciplines,
        full_text_ratio=full_text_ratio,
    )
    return checks, sorted(modules_needing_fix | set(missing_modules))


def run_mechanical_audit_core_hub(
    *,
    hub: CoreHubReport,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
) -> tuple[MechanicalAuditChecks, list[str]]:
    """Deterministic integrity audit for the Executive Hub (`main.md` + `core_tables.json`)."""
    valid_ids = {p.id for p in papers}
    all_cited: list[str] = []
    invalid_ids: set[str] = set()
    flagged_sections: set[str] = set()

    def check_cites(cids: list[str], section: str) -> None:
        for raw_cid in cids:
            cid = raw_cid.strip().strip("[]")
            if not cid:
                continue
            all_cited.append(cid)
            if cid not in valid_ids:
                invalid_ids.add(cid)
                flagged_sections.add(section)

    check_cites(extract_citation_ids(hub.overview_md), "overview")
    if len(hub.overview_md.strip()) < 160:
        flagged_sections.add("overview")

    present_dims: set[str] = set()
    for kt in hub.key_takeaways:
        present_dims.add(kt.dimension_id)
        check_cites(list(kt.citations) + extract_citation_ids(kt.takeaway), kt.dimension_id)
        if len(kt.takeaway.strip()) < 30:
            flagged_sections.add(kt.dimension_id)

    for dp in hub.discipline_perspectives:
        check_cites(
            list(dp.key_citations)
            + extract_citation_ids(dp.framing)
            + extract_citation_ids(dp.primary_methods)
            + extract_citation_ids(dp.blind_spots),
            "interdisciplinary_interfaces",
        )
    for tc in hub.theory_comparisons:
        check_cites(
            list(tc.citations)
            + extract_citation_ids(tc.core_claim)
            + extract_citation_ids(tc.evidence_status)
            + extract_citation_ids(tc.mainstream_response),
            "mainstream_vs_fringe",
        )

    citations_total = len(all_cited)
    citations_valid = sum(1 for cid in all_cited if cid in valid_ids)
    citation_pass_rate = round(citations_valid / citations_total, 4) if citations_total else 1.0

    quotes_total = sum(len(e.verbatim_excerpts) for e in extractions)
    quotes_verified = sum(1 for e in extractions for q in e.verbatim_excerpts if q.verified)
    quote_pass_rate = round(quotes_verified / quotes_total, 4) if quotes_total else 1.0

    missing_dims = [mid for mid in REPORT_MODULE_IDS if mid not in present_dims]
    missing_disciplines = [
        d for d in DISCIPLINE_LABELS.keys() if analysis.discipline_counts.get(d, 0) < 2
    ]
    disc_covered = len(DISCIPLINE_LABELS) - len(missing_disciplines)
    full_text_ratio = round(
        sum(1 for p in papers if p.text_depth == "full_text") / len(papers), 3
    ) if papers else 0.0

    checks = MechanicalAuditChecks(
        citations_total=citations_total,
        citations_valid=citations_valid,
        invalid_citation_ids=sorted(invalid_ids),
        citation_pass_rate=citation_pass_rate,
        quotes_total=quotes_total,
        quotes_verified=quotes_verified,
        quote_pass_rate=quote_pass_rate,
        all_modules_present=len(missing_dims) == 0,
        missing_modules=missing_dims,
        all_tiers_present=True,  # Tiers are on-demand and audited separately!
        disciplinary_coverage_count=disc_covered,
        missing_disciplines=missing_disciplines,
        full_text_ratio=full_text_ratio,
    )
    return checks, sorted(flagged_sections | set(missing_dims))


def run_mechanical_audit_tier(
    *,
    tier_report: TierReport,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
) -> tuple[MechanicalAuditChecks, list[str]]:
    """Deterministic integrity audit for a single on-demand TierReport (`novice|intermediate|expert`)."""
    valid_ids = {p.id for p in papers}
    all_cited: list[str] = []
    invalid_ids: set[str] = set()
    flagged_mods: set[str] = set()

    for cid in extract_citation_ids(tier_report.executive_summary_md):
        all_cited.append(cid)
        if cid not in valid_ids:
            invalid_ids.add(cid)
            flagged_mods.add("executive_summary")

    min_len = {"novice": 120, "intermediate": 160, "expert": 200}.get(tier_report.tier.value, 140)
    present_ids: set[str] = set()
    all_length_ok = True
    for mod in tier_report.modules:
        present_ids.add(mod.module_id)
        if len(mod.body_md.strip()) < min_len:
            all_length_ok = False
            flagged_mods.add(mod.module_id)
        cites = list(mod.key_citations) + extract_citation_ids(mod.body_md) + extract_citation_ids(mod.summary_takeaway)
        for raw_cid in cites:
            cid = raw_cid.strip().strip("[]")
            if not cid:
                continue
            all_cited.append(cid)
            if cid not in valid_ids:
                invalid_ids.add(cid)
                flagged_mods.add(mod.module_id)

    citations_total = len(all_cited)
    citations_valid = sum(1 for cid in all_cited if cid in valid_ids)
    citation_pass_rate = round(citations_valid / citations_total, 4) if citations_total else 1.0

    quotes_total = sum(len(e.verbatim_excerpts) for e in extractions)
    quotes_verified = sum(1 for e in extractions for q in e.verbatim_excerpts if q.verified)
    quote_pass_rate = round(quotes_verified / quotes_total, 4) if quotes_total else 1.0

    missing_mods = [mid for mid in REPORT_MODULE_IDS if mid not in present_ids]
    missing_disciplines = [
        d for d in DISCIPLINE_LABELS.keys() if analysis.discipline_counts.get(d, 0) < 2
    ]
    disc_covered = len(DISCIPLINE_LABELS) - len(missing_disciplines)
    full_text_ratio = round(
        sum(1 for p in papers if p.text_depth == "full_text") / len(papers), 3
    ) if papers else 0.0

    checks = MechanicalAuditChecks(
        citations_total=citations_total,
        citations_valid=citations_valid,
        invalid_citation_ids=sorted(invalid_ids),
        citation_pass_rate=citation_pass_rate,
        quotes_total=quotes_total,
        quotes_verified=quotes_verified,
        quote_pass_rate=quote_pass_rate,
        all_modules_present=len(missing_mods) == 0,
        missing_modules=missing_mods,
        all_tiers_present=all_length_ok and len(missing_mods) == 0,
        disciplinary_coverage_count=disc_covered,
        missing_disciplines=missing_disciplines,
        full_text_ratio=full_text_ratio,
    )
    return checks, sorted(flagged_mods | set(missing_mods))


class RawEpistemicAudit(BaseModel):
    claim_spot_checks: list[ClaimSpotCheck] = Field(default_factory=list)
    disciplinary_balance_score: float = Field(ge=0.0, le=100.0)
    disciplinary_balance_note: str = ""
    fringe_fairness_score: float = Field(ge=0.0, le=100.0)
    fringe_fairness_note: str = ""
    tier_consistency_score: float = Field(ge=0.0, le=100.0)
    tier_consistency_note: str = ""
    flagged_caveats: list[str] = Field(default_factory=list)
    limitations: list[str] = Field(default_factory=list)

    @model_validator(mode="before")
    @classmethod
    def _coerce_llm_output(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data
        out = dict(data)
        for score_key in ("disciplinary_balance_score", "fringe_fairness_score", "tier_consistency_score"):
            val = out.get(score_key)
            if val is not None:
                try:
                    num = float(str(val).replace("%", "").strip())
                    out[score_key] = max(0.0, min(100.0, num))
                except ValueError as exc:
                    raise ValueError(f"Invalid numeric audit score for {score_key}: {val!r}") from exc

        valid_verdicts = {"supported", "partially_supported", "overstated", "unsupported"}
        raw_checks = out.get("claim_spot_checks")
        if isinstance(raw_checks, list):
            cleaned_checks = []
            for item in raw_checks:
                if not isinstance(item, dict):
                    continue
                c = dict(item)
                raw_v = c.get("verdict")
                if not raw_v or not str(raw_v).strip():
                    raise ValueError("Audit claim_spot_checks item missing 'verdict'")
                v = str(raw_v).strip().lower().replace("-", "_").replace(" ", "_")
                if v not in valid_verdicts:
                    if "partial" in v:
                        v = "partially_supported"
                    elif any(
                        k in v
                        for k in (
                            "unsupport",
                            "not_support",
                            "contradict",
                            "refut",
                            "false",
                            "inaccur",
                            "incorrect",
                        )
                    ):
                        v = "unsupported"
                    elif "overst" in v or "overclaim" in v or "exagger" in v:
                        v = "overstated"
                    else:
                        raise ValueError(f"Unknown audit verdict: {raw_v!r}")
                c["verdict"] = v
                c["cited_paper_id"] = str(c.get("cited_paper_id") or "").strip().strip("[]")
                c["module_id"] = str(c.get("module_id") or "overview").strip()
                c["claim"] = str(c.get("claim") or "").strip()
                c["note"] = str(c.get("note") or "").strip()
                if c["claim"]:
                    cleaned_checks.append(c)
            out["claim_spot_checks"] = cleaned_checks

        for list_key in ("flagged_caveats", "limitations"):
            val = out.get(list_key)
            if isinstance(val, str):
                out[list_key] = [val] if val.strip() else []
            elif isinstance(val, list):
                out[list_key] = [str(x).strip() for x in val if str(x).strip()]
        return out


AUDIT_SYSTEM_PROMPT = """You are Agent 6 (Independent Audit & Epistemic QA Agent) for Nosology Atlas.
You are deliberately independent and skeptical. Your job is NOT to praise the report—it is to catch
unsupported claims, overclaiming, disciplinary blind spots, false equivalence or unfair dismissal of
heterodox/fringe theories, and certainty drift between reading levels.

Rules:
1. Spot-check 6–8 concrete factual claims from different sections against the cited paper's actual extracted findings/quotes.
   Classify each verdict honestly: `supported`, `partially_supported`, `overstated`, or `unsupported`.
2. Score `disciplinary_balance_score` (0–100): does the document weigh biological, psychological, social, philosophical,
   and lived-experience evidence fairly without letting one lens erase others?
3. Score `fringe_fairness_score` (0–100): are mainstream consensus, serious heterodox minority views, and fringe/discredited
   theories cleanly distinguished without strawmanning OR false equivalence?
4. Score `tier_consistency_score` (0–100): are uncertainties, caveats, and reader-level calibration preserved honestly?
5. Provide concise, actionable `flagged_caveats` (issues readers should watch out for) and `limitations` (structural gaps
   such as high abstract-only ratio, WEIRD bias, or sparse sociology/philosophy literature)."""


def _build_paper_digest_lines(papers: list[PaperRecord], extractions: list[PaperExtraction]) -> list[str]:
    ext_by_id = {e.paper_id: e for e in extractions}
    lines: list[str] = []
    for p in papers[:50]:
        ext = ext_by_id.get(p.id)
        if ext:
            f_str = "; ".join(f.claim for f in ext.key_findings[:3])
            lines.append(
                f"[{p.id}] ({p.year}) {p.title[:100]} | disc={p.primary_discipline} "
                f"| tier={ext.epistemic_tier.value} | findings={f_str[:260]}"
            )
        else:
            lines.append(f"[{p.id}] ({p.year}) {p.title[:100]} | abstract={p.abstract[:180]}")
    return lines


def _append_standard_limitations(
    mech: MechanicalAuditChecks,
    papers: list[PaperRecord],
    caveats: list[str],
    limitations: list[str],
) -> tuple[list[str], list[str]]:
    out_caveats = list(caveats)
    out_limits = list(limitations)
    if mech.invalid_citation_ids:
        out_caveats.insert(0, f"Invalid citation IDs detected: {', '.join(mech.invalid_citation_ids[:6])}")
    if mech.missing_disciplines:
        pretty = ", ".join(DISCIPLINE_LABELS.get(d, d) for d in mech.missing_disciplines)
        out_limits.append(f"Sparse catalog representation (<2 papers) in: {pretty}.")
    if mech.full_text_ratio < 0.25 and papers:
        out_limits.append(
            f"Only {round(mech.full_text_ratio * 100, 1)}% of cataloged papers had open-access full text; "
            "remaining papers were extracted from abstracts."
        )
    return out_caveats[:10], out_limits[:8]


async def audit_diagnosis_report(
    *,
    node: DiagnosisNode,
    report: DiagnosisReport,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
    llm: LLMGateway,
    tracker: CostTracker | None = None,
    auto_repaired: bool = False,
    emit: Callable[[str, dict[str, Any]], None] | None = None,
) -> tuple[AuditScorecard, list[str]]:
    """Run mechanical + independent epistemic audit on a legacy 3-tier DiagnosisReport."""
    if emit:
        emit("audit", {"message": "Running mechanical citation, quote, and coverage gates..."})

    mech, mech_repair_mods = run_mechanical_audit(
        report=report, papers=papers, extractions=extractions, analysis=analysis
    )

    if emit:
        emit(
            "audit",
            {
                "citations_valid": mech.citations_valid,
                "citations_total": mech.citations_total,
                "message": (
                    f"Mechanical gate: {mech.citations_valid}/{mech.citations_total} citations verified, "
                    f"{mech.quotes_verified}/{mech.quotes_total} verbatim quotes verified. "
                    "Running independent epistemic audit..."
                ),
            },
        )

    paper_digest_lines = _build_paper_digest_lines(papers, extractions)

    report_digest: list[dict[str, Any]] = []
    for m in report.modules:
        report_digest.append(
            {
                "module_id": m.module_id,
                "summary_takeaway": m.summary_takeaway,
                "novice_excerpt": m.novice_md[:600],
                "expert_excerpt": m.expert_md[:1000],
                "key_citations": m.key_citations[:8],
                "theory_comparisons": [t.model_dump() for t in m.theory_comparisons[:5]],
            }
        )

    prompt = (
        f"Diagnosis: {node.name} (status: {node.status.value})\n"
        f"Mechanical Gate Results: {mech.model_dump_json()}\n"
        f"Corpus Stats: {json.dumps(analysis.corpus_stats)}\n"
        f"WEIRD Share: {analysis.weird_analysis.get('weird_pct')}% | Cross-Discipline Cohesion: {analysis.citation_matrix.cross_discipline_index}/100\n\n"
        "=== SOURCE PAPER DIGEST ===\n"
        + "\n".join(paper_digest_lines)
        + "\n\n=== GENERATED REPORT DIGEST ===\n"
        + json.dumps(report_digest, ensure_ascii=False)[:18000]
        + "\n\nAudit this report rigorously and return JSON matching: "
        "{claim_spot_checks: [{module_id, claim, cited_paper_id, verdict, note}], "
        "disciplinary_balance_score, disciplinary_balance_note, fringe_fairness_score, "
        "fringe_fairness_note, tier_consistency_score, tier_consistency_note, "
        "flagged_caveats, limitations}."
    )

    raw_epistemic, _model = await llm.complete_json(
        system=AUDIT_SYSTEM_PROMPT,
        prompt=prompt + " Keep each spot-check note and caveat crisp (1–2 sentences).",
        schema=RawEpistemicAudit,
        role="audit",
        stage="agent6_audit",
        max_tokens=5200,
        temperature=0.1,
        prompt_version="aud-v2",
        tracker=tracker,
    )

    epistemic = EpistemicAuditChecks(
        claim_spot_checks=raw_epistemic.claim_spot_checks,
        disciplinary_balance_score=raw_epistemic.disciplinary_balance_score,
        disciplinary_balance_note=raw_epistemic.disciplinary_balance_note,
        fringe_fairness_score=raw_epistemic.fringe_fairness_score,
        fringe_fairness_note=raw_epistemic.fringe_fairness_note,
        tier_consistency_score=raw_epistemic.tier_consistency_score,
        tier_consistency_note=raw_epistemic.tier_consistency_note,
    )

    cite_pts = mech.citation_pass_rate * 20.0
    quote_pts = mech.quote_pass_rate * 8.0
    struct_pts = (6.0 if mech.all_modules_present else 2.0) + (6.0 if mech.all_tiers_present else 2.0)
    mech_total = cite_pts + quote_pts + struct_pts

    spot_weights = {"supported": 1.0, "partially_supported": 0.72, "overstated": 0.35, "unsupported": 0.0}
    spot_ratio = (
        sum(spot_weights.get(c.verdict, 0.5) for c in epistemic.claim_spot_checks) / len(epistemic.claim_spot_checks)
        if epistemic.claim_spot_checks
        else 0.75
    )

    epistemic_total = (
        spot_ratio * 24.0
        + (epistemic.disciplinary_balance_score / 100.0) * 12.0
        + (epistemic.fringe_fairness_score / 100.0) * 12.0
        + (epistemic.tier_consistency_score / 100.0) * 12.0
    )

    overall_score = round(max(0.0, min(100.0, mech_total + epistemic_total)), 1)
    grade = _grade_for_score(overall_score)
    caveats, limitations = _append_standard_limitations(
        mech, papers, raw_epistemic.flagged_caveats, raw_epistemic.limitations
    )

    repair_modules = set(mech_repair_mods)
    for sc in epistemic.claim_spot_checks:
        if sc.verdict == "unsupported" and sc.module_id in REPORT_MODULE_IDS:
            repair_modules.add(sc.module_id)

    scorecard = AuditScorecard(
        diagnosis_id=node.id,
        run_id=report.run_id,
        overall_score=overall_score,
        grade=grade,
        mechanical=mech,
        epistemic=epistemic,
        flagged_caveats=caveats,
        limitations=limitations,
        auto_repaired=auto_repaired,
        total_cost_usd=tracker.total_cost_usd if tracker else 0.0,
        stage_costs=dict(tracker.stage_costs) if tracker else {},
        models_used=dict(tracker.models_used) if tracker else {},
    )

    if emit:
        emit(
            "audit",
            {
                "overall_score": overall_score,
                "grade": grade,
                "repair_needed": len(repair_modules) > 0,
                "message": f"Audit complete: Grade {grade} ({overall_score}/100).",
            },
        )

    return scorecard, sorted(repair_modules)


def compute_base_scorecard(
    *,
    diagnosis_id: str,
    run_id: str,
    mech: MechanicalAuditChecks,
    raw_epistemic: RawEpistemicAudit,
    papers: list[PaperRecord],
    auto_repaired: bool = False,
    tracker: CostTracker | None = None,
) -> tuple[AuditScorecard, list[str]]:
    """Deterministic score assembly for a Core Hub (`scope='base'`) audit (used by both live LLM and bulk CLI)."""
    epistemic = EpistemicAuditChecks(
        claim_spot_checks=raw_epistemic.claim_spot_checks,
        disciplinary_balance_score=raw_epistemic.disciplinary_balance_score,
        disciplinary_balance_note=raw_epistemic.disciplinary_balance_note,
        fringe_fairness_score=raw_epistemic.fringe_fairness_score,
        fringe_fairness_note=raw_epistemic.fringe_fairness_note,
        tier_consistency_score=raw_epistemic.tier_consistency_score,
        tier_consistency_note=raw_epistemic.tier_consistency_note
        or "Reading-level explanation tiers are generated and audited on demand.",
    )
    # 40 pts mechanical + 60 pts epistemic (no penalty for ungenerated tiers)
    mech_total = (
        mech.citation_pass_rate * 22.0
        + mech.quote_pass_rate * 10.0
        + (8.0 if mech.all_modules_present else 3.0)
    )
    spot_weights = {"supported": 1.0, "partially_supported": 0.72, "overstated": 0.35, "unsupported": 0.0}
    spot_ratio = (
        sum(spot_weights.get(c.verdict, 0.5) for c in epistemic.claim_spot_checks) / len(epistemic.claim_spot_checks)
        if epistemic.claim_spot_checks
        else 0.75
    )
    epistemic_total = (
        spot_ratio * 28.0
        + (epistemic.disciplinary_balance_score / 100.0) * 16.0
        + (epistemic.fringe_fairness_score / 100.0) * 16.0
    )
    overall_score = round(max(0.0, min(100.0, mech_total + epistemic_total)), 1)
    grade = _grade_for_score(overall_score)
    caveats, limitations = _append_standard_limitations(
        mech, papers, raw_epistemic.flagged_caveats, raw_epistemic.limitations
    )

    repair_sections = [
        sc.module_id for sc in epistemic.claim_spot_checks if sc.verdict == "unsupported"
    ]
    scorecard = AuditScorecard(
        diagnosis_id=diagnosis_id,
        run_id=run_id,
        overall_score=overall_score,
        grade=grade,
        mechanical=mech,
        epistemic=epistemic,
        flagged_caveats=caveats,
        limitations=limitations,
        auto_repaired=auto_repaired,
        total_cost_usd=tracker.total_cost_usd if tracker else 0.0,
        stage_costs=dict(tracker.stage_costs) if tracker else {},
        models_used=dict(tracker.models_used) if tracker else {},
    )
    return scorecard, sorted(set(repair_sections))


async def audit_core_hub(
    *,
    node: DiagnosisNode,
    hub: CoreHubReport,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
    llm: LLMGateway,
    tracker: CostTracker | None = None,
    auto_repaired: bool = False,
    emit: Callable[[str, dict[str, Any]], None] | None = None,
) -> tuple[AuditScorecard, list[str]]:
    """Scoped `base` audit for the Executive Overview & Reference Hub (`main.md` + `core_tables.json`)."""
    if emit:
        emit("audit", {"message": "Running mechanical citation, quote, and hub-completeness gates..."})

    mech, mech_flagged = run_mechanical_audit_core_hub(
        hub=hub, papers=papers, extractions=extractions, analysis=analysis
    )
    paper_digest_lines = _build_paper_digest_lines(papers, extractions)
    hub_digest = {
        "overview_md": hub.overview_md,
        "key_takeaways": [kt.model_dump() for kt in hub.key_takeaways],
        "discipline_perspectives": [dp.model_dump() for dp in hub.discipline_perspectives],
        "theory_comparisons": [tc.model_dump() for tc in hub.theory_comparisons],
    }

    prompt = (
        f"Diagnosis: {node.name} (status: {node.status.value}) — SCOPE: EXECUTIVE HUB (base audit; "
        "on-demand Novice/Intermediate/Expert pages are scored separately when generated).\n"
        f"Mechanical Gate Results: {mech.model_dump_json()}\n"
        f"Corpus Stats: {json.dumps(analysis.corpus_stats)}\n"
        f"WEIRD Share: {analysis.weird_analysis.get('weird_pct')}% | "
        f"Cross-Discipline Cohesion: {analysis.citation_matrix.cross_discipline_index}/100\n\n"
        "=== SOURCE PAPER DIGEST ===\n"
        + "\n".join(paper_digest_lines)
        + "\n\n=== EXECUTIVE HUB TO AUDIT ===\n"
        + json.dumps(hub_digest, ensure_ascii=False)[:16000]
        + "\n\nSpot-check 6–8 concrete claims across the overview, takeaways, discipline perspectives, and theory table. "
        "Set `tier_consistency_score` to 100 and note 'On-demand tiers audited separately'. "
        "Keep every note crisp (1–2 sentences)."
    )

    raw_epistemic, _ = await llm.complete_json(
        system=AUDIT_SYSTEM_PROMPT,
        prompt=prompt,
        schema=RawEpistemicAudit,
        role="audit",
        stage="agent6_audit_base",
        max_tokens=4800,
        temperature=0.1,
        prompt_version="aud-base-v2",
        tracker=tracker,
    )

    scorecard, ep_flagged = compute_base_scorecard(
        diagnosis_id=node.id,
        run_id=hub.run_id,
        mech=mech,
        raw_epistemic=raw_epistemic,
        papers=papers,
        auto_repaired=auto_repaired,
        tracker=tracker,
    )
    repair_needed = sorted(set(mech_flagged) | set(ep_flagged))
    if emit:
        emit(
            "audit",
            {
                "scope": "base",
                "overall_score": scorecard.overall_score,
                "grade": scorecard.grade,
                "repair_needed": len(repair_needed) > 0,
                "message": f"Base hub audit complete: Grade {scorecard.grade} ({scorecard.overall_score}/100).",
            },
        )
    return scorecard, repair_needed


async def audit_tier_report(
    *,
    node: DiagnosisNode,
    tier_report: TierReport,
    core_hub: CoreHubReport | None,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
    llm: LLMGateway,
    tracker: CostTracker | None = None,
    auto_repaired: bool = False,
    emit: Callable[[str, dict[str, Any]], None] | None = None,
) -> tuple[AuditScorecard, list[str]]:
    """Scoped audit for one on-demand TierReport (`novice`, `intermediate`, or `expert`)."""
    tier_key = tier_report.tier.value
    if emit:
        emit("audit", {"message": f"Auditing {tier_key.title()} page citations, register, and caveat fidelity..."})

    mech, mech_flagged = run_mechanical_audit_tier(
        tier_report=tier_report, papers=papers, extractions=extractions, analysis=analysis
    )
    paper_digest_lines = _build_paper_digest_lines(papers, extractions)
    tier_digest = {
        "tier": tier_key,
        "executive_summary_md": tier_report.executive_summary_md,
        "modules": [
            {
                "module_id": m.module_id,
                "summary_takeaway": m.summary_takeaway,
                "body_excerpt": m.body_md[:900],
                "key_citations": m.key_citations[:6],
            }
            for m in tier_report.modules
        ],
    }
    hub_ref = core_hub.overview_md[:1200] if core_hub else "(No base hub reference)"

    prompt = (
        f"Diagnosis: {node.name} — SCOPE: {tier_key.upper()} ON-DEMAND TIER AUDIT.\n"
        f"Mechanical Gate Results: {mech.model_dump_json()}\n"
        f"Main Hub Overview Reference:\n{hub_ref}\n\n"
        "=== SOURCE PAPER DIGEST ===\n"
        + "\n".join(paper_digest_lines)
        + f"\n\n=== {tier_key.upper()} TIER CONTENT TO AUDIT ===\n"
        + json.dumps(tier_digest, ensure_ascii=False)[:16000]
        + "\n\nSpot-check 6 claims across modules. Score `tier_consistency_score` specifically on "
        f"(a) appropriate {tier_key} register calibration and (b) preserving caveats & uncertainties from the Main Hub. "
        "Keep every note crisp (1–2 sentences)."
    )

    raw_epistemic, _ = await llm.complete_json(
        system=AUDIT_SYSTEM_PROMPT,
        prompt=prompt,
        schema=RawEpistemicAudit,
        role="audit",
        stage=f"agent6_audit_{tier_key}",
        max_tokens=4800,
        temperature=0.1,
        prompt_version=f"aud-{tier_key}-v2",
        tracker=tracker,
    )

    epistemic = EpistemicAuditChecks(
        claim_spot_checks=raw_epistemic.claim_spot_checks,
        disciplinary_balance_score=raw_epistemic.disciplinary_balance_score,
        disciplinary_balance_note=raw_epistemic.disciplinary_balance_note,
        fringe_fairness_score=raw_epistemic.fringe_fairness_score,
        fringe_fairness_note=raw_epistemic.fringe_fairness_note,
        tier_consistency_score=raw_epistemic.tier_consistency_score,
        tier_consistency_note=raw_epistemic.tier_consistency_note,
    )
    mech_total = (
        mech.citation_pass_rate * 20.0
        + mech.quote_pass_rate * 8.0
        + (6.0 if mech.all_modules_present else 2.0)
        + (6.0 if mech.all_tiers_present else 2.0)
    )
    spot_weights = {"supported": 1.0, "partially_supported": 0.72, "overstated": 0.35, "unsupported": 0.0}
    spot_ratio = (
        sum(spot_weights.get(c.verdict, 0.5) for c in epistemic.claim_spot_checks) / len(epistemic.claim_spot_checks)
        if epistemic.claim_spot_checks
        else 0.75
    )
    epistemic_total = (
        spot_ratio * 24.0
        + (epistemic.disciplinary_balance_score / 100.0) * 10.0
        + (epistemic.fringe_fairness_score / 100.0) * 10.0
        + (epistemic.tier_consistency_score / 100.0) * 16.0
    )
    overall_score = round(max(0.0, min(100.0, mech_total + epistemic_total)), 1)
    grade = _grade_for_score(overall_score)
    caveats, limitations = _append_standard_limitations(
        mech, papers, raw_epistemic.flagged_caveats, raw_epistemic.limitations
    )

    repair_mods = set(mech_flagged)
    for sc in epistemic.claim_spot_checks:
        if sc.verdict == "unsupported" and sc.module_id in REPORT_MODULE_IDS:
            repair_mods.add(sc.module_id)

    scorecard = AuditScorecard(
        diagnosis_id=node.id,
        run_id=tier_report.run_id,
        overall_score=overall_score,
        grade=grade,
        mechanical=mech,
        epistemic=epistemic,
        flagged_caveats=caveats,
        limitations=limitations,
        auto_repaired=auto_repaired,
        total_cost_usd=tracker.total_cost_usd if tracker else 0.0,
        stage_costs=dict(tracker.stage_costs) if tracker else {},
        models_used=dict(tracker.models_used) if tracker else {},
    )
    if emit:
        emit(
            "audit",
            {
                "scope": tier_key,
                "overall_score": overall_score,
                "grade": grade,
                "repair_needed": len(repair_mods) > 0,
                "message": f"{tier_key.title()} audit complete: Grade {grade} ({overall_score}/100).",
            },
        )
    return scorecard, sorted(repair_mods)

