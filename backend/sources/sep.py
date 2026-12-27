"""Polite, disk-cached Stanford Encyclopedia of Philosophy (SEP) enrichment for philosophy of psychiatry."""

from __future__ import annotations

import hashlib
import html
import re
from pathlib import Path
from typing import Any

import httpx

from backend.config import settings
from backend.models import DiagnosisNode, Discipline, PaperRecord

SEP_BASE = "https://plato.stanford.edu/entries"

# Curated mapping from diagnosis IDs/clusters to directly relevant peer-reviewed SEP entries
SEP_ENTRIES_BY_DIAGNOSIS: dict[str, list[tuple[str, str]]] = {
    "major_depressive_disorder": [
        ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
        ("emotion", "Emotion (Stanford Encyclopedia of Philosophy)"),
    ],
    "adhd": [
        ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
        ("attention", "Attention (Stanford Encyclopedia of Philosophy)"),
    ],
    "autism_spectrum_disorder": [
        ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
        ("disability", "Disability: Definitions, Models, Experience (SEP)"),
    ],
    "schizophrenia": [
        ("delusion", "Delusion (Stanford Encyclopedia of Philosophy)"),
        ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
    ],
    "delusional_disorder": [
        ("delusion", "Delusion (Stanford Encyclopedia of Philosophy)"),
        ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
    ],
    "alcohol_use_disorder": [
        ("addiction", "Addiction (Stanford Encyclopedia of Philosophy)"),
        ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
    ],
    "opioid_use_disorder": [
        ("addiction", "Addiction (Stanford Encyclopedia of Philosophy)"),
    ],
    "gambling_disorder": [
        ("addiction", "Addiction (Stanford Encyclopedia of Philosophy)"),
    ],
    "post_traumatic_stress_disorder": [
        ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
        ("memory", "Memory (Stanford Encyclopedia of Philosophy)"),
    ],
    "complex_ptsd": [
        ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
    ],
    "occupational_burnout": [
        ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
        ("wellbeing", "Well-Being (Stanford Encyclopedia of Philosophy)"),
    ],
    "borderline_personality_disorder": [
        ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
        ("personal-identity", "Personal Identity (Stanford Encyclopedia of Philosophy)"),
    ],
    "dissociative_identity_disorder": [
        ("personal-identity", "Personal Identity (Stanford Encyclopedia of Philosophy)"),
        ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
    ],
}

DEFAULT_SEP_ENTRIES: list[tuple[str, str]] = [
    ("mental-disorder", "Mental Disorder (Stanford Encyclopedia of Philosophy)"),
]


def _extract_sep_main_text(raw_html: str, max_chars: int = 16000) -> tuple[str, str, str, int | None]:
    """Return `(title, author_line, clean_text, year)` from an SEP HTML entry."""
    title_m = re.search(r"<h1[^>]*>(.*?)</h1>", raw_html, re.S | re.I)
    title = html.unescape(re.sub(r"<[^>]+>", "", title_m.group(1))).strip() if title_m else ""

    # Pull citation metadata if present
    year: int | None = None
    pub_m = re.search(r"First published.*?(19|20)\d{2}|substantive revision.*?(19|20)\d{2}", raw_html, re.I)
    if pub_m:
        ym = re.findall(r"(?:19|20)\d{2}", pub_m.group(0))
        if ym:
            year = int(ym[-1])

    author_m = re.search(r'<meta\s+name="DC\.creator"\s+content="([^"]+)"', raw_html, re.I)
    author = html.unescape(author_m.group(1)).strip() if author_m else "SEP Editorial Authors"

    # Extract main body (#aueditable or #main-text)
    body_m = re.search(r'id="main-text"[^>]*>([\s\S]*?)<div id="bibliography"', raw_html, re.I)
    chunk = body_m.group(1) if body_m else raw_html
    chunk = re.sub(r"<(script|style)[^>]*>[\s\S]*?</\1>", " ", chunk, flags=re.I)
    chunk = re.sub(r"</?(p|h2|h3|li|div|blockquote)[^>]*>", "\n", chunk, flags=re.I)
    chunk = re.sub(r"<[^>]+>", " ", chunk)
    clean = html.unescape(chunk)
    clean = re.sub(r"[ \t]+", " ", clean)
    clean = re.sub(r"\n{3,}", "\n\n", clean).strip()
    return title, author, clean[:max_chars], year


async def fetch_sep_philosophy_sources(
    node: DiagnosisNode,
    run_id: str,
    cache_dir: Path | None = None,
) -> list[PaperRecord]:
    """Politely fetch and cache 1–2 relevant Stanford Encyclopedia of Philosophy articles."""
    cdir = Path(cache_dir or (settings.cache_dir / "sep"))
    cdir.mkdir(parents=True, exist_ok=True)
    texts_dir = settings.cache_dir / "texts" / node.id
    texts_dir.mkdir(parents=True, exist_ok=True)

    targets = SEP_ENTRIES_BY_DIAGNOSIS.get(node.id, DEFAULT_SEP_ENTRIES)[:2]
    records: list[PaperRecord] = []

    async with httpx.AsyncClient(
        timeout=20.0,
        headers={"User-Agent": "NosologyAtlas/0.1 (polite academic reference reader)"},
        follow_redirects=True,
    ) as client:
        for slug, fallback_title in targets:
            cache_html = cdir / f"{slug}.html"
            raw_html = ""
            if cache_html.exists():
                raw_html = cache_html.read_text(encoding="utf-8")
            else:
                try:
                    resp = await client.get(f"{SEP_BASE}/{slug}/")
                    if resp.status_code == 200 and len(resp.text) > 2000:
                        raw_html = resp.text
                        tmp = cache_html.with_suffix(".tmp")
                        tmp.write_text(raw_html, encoding="utf-8")
                        tmp.replace(cache_html)
                except Exception:
                    continue

            if not raw_html:
                continue

            title, author, clean_text, year = _extract_sep_main_text(raw_html)
            if len(clean_text) < 400:
                continue

            pid = f"P-{hashlib.sha256(f'sep:{slug}'.encode()).hexdigest()[:10].upper()}"
            text_file = texts_dir / f"{pid}.txt"
            text_file.write_text(clean_text, encoding="utf-8")

            records.append(
                PaperRecord(
                    id=pid,
                    diagnosis_id=node.id,
                    run_id=run_id,
                    title=f"{title or fallback_title} (Stanford Encyclopedia of Philosophy)",
                    authors=[author],
                    year=year,
                    venue="Stanford Encyclopedia of Philosophy",
                    url=f"{SEP_BASE}/{slug}/",
                    open_access_url=f"{SEP_BASE}/{slug}/",
                    is_open_access=True,
                    citation_count=250,
                    primary_discipline=Discipline.PHILOSOPHY_OF_PSYCHIATRY.value,
                    secondary_disciplines=[Discipline.PSYCHIATRY.value],
                    retrieval_track="philosophy_epistemology",
                    study_type_hint="philosophical_conceptual",
                    author_countries=["US"],
                    abstract=clean_text[:1200],
                    text_depth="full_text",
                    cached_text_path=str(text_file),
                )
            )
    return records
