"""Polite, disk-cached Europe PMC / PubMed client with Open-Access full-text XML extraction."""

from __future__ import annotations

import asyncio
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import httpx

from backend.config import settings

EPMC_BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest"


def strip_xml_text(elem: ET.Element | None) -> str:
    if elem is None:
        return ""
    text = "".join(elem.itertext())
    return re.sub(r"\s+", " ", text).strip()


def parse_pmc_fulltext_xml(xml_str: str, max_chars: int = 18000) -> str:
    """Extract readable structured sections (Abstract, Intro, Methods, Results, Discussion) from JATS XML."""
    try:
        root = ET.fromstring(xml_str)
    except ET.ParseError:
        cleaned = re.sub(r"<[^>]+>", " ", xml_str)
        return re.sub(r"\s+", " ", cleaned).strip()[:max_chars]

    sections: list[str] = []

    abstract_el = root.find(".//abstract")
    if abstract_el is not None:
        abs_text = strip_xml_text(abstract_el)
        if abs_text:
            sections.append(f"ABSTRACT:\n{abs_text}")

    body = root.find(".//body")
    if body is not None:
        for sec in body.findall("./sec"):
            title_el = sec.find("./title")
            sec_title = strip_xml_text(title_el) if title_el is not None else "SECTION"
            sec_text = strip_xml_text(sec)
            if sec_title and sec_text.startswith(sec_title):
                sec_text = sec_text[len(sec_title) :].strip()
            if len(sec_text) > 80:
                sections.append(f"{sec_title.upper()}:\n{sec_text}")
        if len(sections) <= 1:
            body_text = strip_xml_text(body)
            if body_text:
                sections.append(f"BODY:\n{body_text}")

    joined = "\n\n".join(sections).strip()
    if len(joined) <= max_chars:
        return joined

    # Preserve abstract + discussion/conclusion when truncating long full texts
    head = joined[: int(max_chars * 0.65)]
    tail = joined[-int(max_chars * 0.30) :]
    return f"{head}\n\n[...middle section trimmed for length...]\n\n{tail}"


class EuropePMCClient:
    """Async client for Europe PMC (PubMed + open-access PMC full-text XML) with local caching."""

    def __init__(self, cache_dir: Path | None = None) -> None:
        self.cache_dir = Path(cache_dir or (settings.cache_dir / "epmc"))
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self._headers = {"User-Agent": "NosologyAtlas/0.1 (research synthesis tool)"}

    def _cache_file(self, key: str, ext: str = "json") -> Path:
        digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
        return self.cache_dir / f"{digest[:24]}.{ext}"

    async def search(self, query: str, *, page_size: int = 12) -> list[dict[str, Any]]:
        cache_path = self._cache_file(f"search|{query}|{page_size}", "json")
        if cache_path.exists():
            return json.loads(cache_path.read_text(encoding="utf-8"))

        params = {
            "query": query,
            "resultType": "core",
            "format": "json",
            "pageSize": min(page_size, 25),
            "sort": "CITED desc",
        }
        async with httpx.AsyncClient(timeout=25.0, headers=self._headers) as client:
            for attempt in range(3):
                try:
                    resp = await client.get(f"{EPMC_BASE}/search", params=params)
                    if resp.status_code == 429:
                        await asyncio.sleep(1.2 * (attempt + 1))
                        continue
                    resp.raise_for_status()
                    results = list((resp.json().get("resultList") or {}).get("result") or [])
                    tmp = cache_path.with_suffix(".tmp")
                    tmp.write_text(json.dumps(results, ensure_ascii=False), encoding="utf-8")
                    tmp.replace(cache_path)
                    return results
                except Exception:
                    if attempt < 2:
                        await asyncio.sleep(0.8 * (attempt + 1))
        return []

    async def lookup_pmcid_by_doi(self, doi: str) -> str:
        if not doi:
            return ""
        results = await self.search(f'DOI:"{doi}"', page_size=2)
        for item in results:
            pmcid = str(item.get("pmcid") or "").strip()
            if pmcid:
                return pmcid
        return ""

    async def fetch_full_text(self, pmcid: str, max_chars: int = 18000) -> str:
        """Download and parse open-access full text XML for a PMC article if available."""
        clean_id = pmcid.strip().upper()
        if not clean_id:
            return ""
        if not clean_id.startswith("PMC"):
            clean_id = f"PMC{clean_id}"

        cache_path = self._cache_file(f"fulltext|{clean_id}", "txt")
        if cache_path.exists():
            return cache_path.read_text(encoding="utf-8")[:max_chars]

        url = f"{EPMC_BASE}/{clean_id}/fullTextXML"
        async with httpx.AsyncClient(timeout=25.0, headers=self._headers) as client:
            try:
                resp = await client.get(url)
                if resp.status_code != 200 or not resp.text.strip():
                    return ""
                parsed = parse_pmc_fulltext_xml(resp.text, max_chars=max_chars)
                if parsed:
                    tmp = cache_path.with_suffix(".tmp")
                    tmp.write_text(parsed, encoding="utf-8")
                    tmp.replace(cache_path)
                return parsed
            except Exception:
                return ""
