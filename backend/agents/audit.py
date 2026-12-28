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

from pydantic import BaseModel, Field

from backend.llm.gateway import CostTracker, LLMGateway
from backend.models import (
    AnalysisArtifact,
    AuditScorecard,
    ClaimSpotCheck,
    DiagnosisNode,
    DiagnosisReport,
    DISCIPLINE_LABELS,
    EpistemicAuditChecks,
    MechanicalAuditChecks,
    PaperExtraction,
    PaperRecord,
    REPORT_MODULE_IDS,
)

CITATION_PATTERN = re.compile(r"\[(P-[A-Z0-9]{6,16})\]")


def extract_citation_ids(text: str) -> list[str]:
    return CITATION_PATTERN.findall(text or "")


def run_mechanical_audit(
    *,
    report: DiagnosisReport,
    papers: list[PaperRecord],
    extractions: list[PaperExtraction],
    analysis: AnalysisArtifact,
) -> tuple[MechanicalAuditChecks, list[str]]:
    """Run 100% deterministic integrity checks on the generated report and corpus.

    Returns `(MechanicalAuditChecks, list_of_module_ids_with_invalid_citations)`.
    """
    valid_ids = {p.id for p in papers}
    all_cited: list[str] = []
    invalid_ids: set[str] = set()
    modules_needing_fix: set[str] = set()

    # Check executive summary citations
    for tier_txt in (
        report.executive_summary.novice,
        report.executive_summary.intermediate,
        report.executive_summary.expert,
    ):
        for cid in extract_citation_ids(tier_txt):
            all_cited.append(cid)
            if cid not in valid_ids:
                invalid_ids.add(cid)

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
        for tc in mod.theory_comparisons:
            mod_citations.extend(tc.citations)
            mod_citations.extend(extract_citation_ids(tc.core_claim))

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


class RawEpistemicAudit(BaseModel):
    claim_spot_checks: list[ClaimSpotCheck] = Field(default_factory=list)
    disciplinary_balance_score: float = Field(ge=0.0, le=100.0, default=80.0)
    disciplinary_balance_note: str = ""
    fringe_fairness_score: float = Field(ge=0.0, le=100.0, default=80.0)
    fringe_fairness_note: str = ""
    tier_consistency_score: float = Field(ge=0.0, le=100.0, default=80.0)
    tier_consistency_note: str = ""
    flagged_caveats: list[str] = Field(default_factory=list)
    limitations: list[str] = Field(default_factory=list)


AUDIT_SYSTEM_PROMPT = """You are Agent 6 (Independent Audit & Epistemic QA Agent) for Nosology Atlas.
You are deliberately independent and skeptical. Your job is NOT to praise the report—it is to catch
unsupported claims, overclaiming, disciplinary blind spots, false equivalence or unfair dismissal of
heterodox/fringe theories, and certainty drift between Novice and Expert reading levels.

Rules:
1. Spot-check 6–8 concrete factual claims from different modules against the cited paper's actual extracted findings/quotes.
   Classify each verdict honestly: `supported`, `partially_supported`, `overstated`, or `unsupported`.
2. Score `disciplinary_balance_score` (0–100): does the report weigh biological, psychological, social, philosophical,
   and lived-experience evidence fairly without letting one lens erase others?
3. Score `fringe_fairness_score` (0–100): are mainstream consensus, serious heterodox minority views, and fringe/discredited
   theories cleanly distinguished without strawmanning OR false equivalence?
4. Score `tier_consistency_score` (0–100): does the Novice tier preserve the core uncertainties and caveats stated in Expert?
5. Provide concise, actionable `flagged_caveats` (issues readers should watch out for) and `limitations` (structural gaps
   such as high abstract-only ratio, WEIRD bias, or sparse sociology/philosophy literature)."""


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
    """Run mechanical + independent epistemic audit and return `(AuditScorecard, modules_needing_repair)`."""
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

    # Compact paper evidence lookup for the independent verifier
    ext_by_id = {e.paper_id: e for e in extractions}
    paper_digest_lines: list[str] = []
    for p in papers[:50]:
        ext = ext_by_id.get(p.id)
        if ext:
            f_str = "; ".join(f.claim for f in ext.key_findings[:3])
            paper_digest_lines.append(
                f"[{p.id}] ({p.year}) {p.title[:100]} | disc={p.primary_discipline} | tier={ext.epistemic_tier.value} | findings={f_str[:260]}"
            )
        else:
            paper_digest_lines.append(f"[{p.id}] ({p.year}) {p.title[:100]} | abstract={p.abstract[:180]}")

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

    # Compute transparent composite score (0..100)
    # 40% mechanical integrity + 60% epistemic verification
    cite_pts = mech.citation_pass_rate * 20.0
    quote_pts = mech.quote_pass_rate * 8.0
    struct_pts = (6.0 if mech.all_modules_present else 2.0) + (6.0 if mech.all_tiers_present else 2.0)
    mech_total = cite_pts + quote_pts + struct_pts  # max 40

    spot_weights = {"supported": 1.0, "partially_supported": 0.72, "overstated": 0.35, "unsupported": 0.0}
    if epistemic.claim_spot_checks:
        spot_ratio = sum(spot_weights.get(c.verdict, 0.5) for c in epistemic.claim_spot_checks) / len(
            epistemic.claim_spot_checks
        )
    else:
        spot_ratio = 0.75

    epistemic_total = (
        spot_ratio * 24.0
        + (epistemic.disciplinary_balance_score / 100.0) * 12.0
        + (epistemic.fringe_fairness_score / 100.0) * 12.0
        + (epistemic.tier_consistency_score / 100.0) * 12.0
    )  # max 60

    overall_score = round(max(0.0, min(100.0, mech_total + epistemic_total)), 1)
    if overall_score >= 88.0:
        grade = "A"
    elif overall_score >= 75.0:
        grade = "B"
    elif overall_score >= 60.0:
        grade = "C"
    else:
        grade = "D"

    caveats = list(raw_epistemic.flagged_caveats)
    limitations = list(raw_epistemic.limitations)
    if mech.invalid_citation_ids:
        caveats.insert(0, f"Invalid citation IDs detected: {', '.join(mech.invalid_citation_ids[:6])}")
    if mech.missing_disciplines:
        pretty = ", ".join(DISCIPLINE_LABELS.get(d, d) for d in mech.missing_disciplines)
        limitations.append(f"Sparse catalog representation (<2 papers) in: {pretty}.")
    if mech.full_text_ratio < 0.25 and papers:
        limitations.append(
            f"Only {round(mech.full_text_ratio * 100, 1)}% of cataloged papers had open-access full text; "
            "remaining papers were extracted from abstracts."
        )

    # Identify modules needing auto-repair (invalid citations or explicit unsupported claims)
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
        flagged_caveats=caveats[:10],
        limitations=limitations[:8],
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
