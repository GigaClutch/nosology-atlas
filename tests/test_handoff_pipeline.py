"""Tests for External Gemini/Claude Handoff Kit and `to_review` workflow."""

from __future__ import annotations

import json
from pathlib import Path

from backend.handoff import strip_json_fences


def test_strip_json_fences_handles_fenced_and_prefixed_outputs() -> None:
    fenced = """Here is the requested JSON:
```json
[{"paper_id": "P-1111111111", "primary_discipline": "psychiatry"}]
```
Hope this helps!"""
    parsed = strip_json_fences(fenced)
    assert isinstance(parsed, list)
    assert parsed[0]["paper_id"] == "P-1111111111"

    raw_obj = 'Note: audited carefully.\n{"disciplinary_balance_score": 90, "claim_spot_checks": []}'
    parsed_obj = strip_json_fences(raw_obj)
    assert isinstance(parsed_obj, dict)
    assert parsed_obj["disciplinary_balance_score"] == 90


def test_handoff_prompts_and_pilot_bundle_exist() -> None:
    root = Path(__file__).resolve().parent.parent
    for fname in ("README.md", "prompts/01_extract_papers.md", "prompts/02_synthesize_hub.md", "prompts/03_independent_audit.md"):
        p = root / "handoff" / fname
        assert p.exists(), f"Missing handoff file: {p}"
        assert len(p.read_text(encoding="utf-8")) > 400

    pilot = root / "handoff" / "outbox" / "hoarding_disorder" / "01_extraction_bundle.md"
    assert pilot.exists()
    content = pilot.read_text(encoding="utf-8")
    assert "TARGET DIAGNOSIS: Hoarding Disorder" in content
    assert "SOURCE_TEXT" in content
    assert json.loads((root / "handoff" / "to_review" / "review_state.json").read_text(encoding="utf-8"))["items"]["hoarding_disorder"]["core_packet_size"] == 44
