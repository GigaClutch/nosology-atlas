"""Polite, disk-cached NCBI PubMed / PMC E-utilities + Europe PMC client.

NCBI E-utilities provides reliable, free, key-optional access to:
- PubMed search (`esearch`) and full article XML (`efetch?db=pubmed`) including abstracts,
  MeSH descriptors, publication types, author affiliation countries (for WEIRD bias), DOIs,
  PMCIDs, and `ReferenceList` cited PMIDs (for real cross-discipline citation matrices).
- PMC open-access full-text JATS XML (`efetch?db=pmc`) parsed into clean structured sections.
- Multi-decade publication counts via PubMed date-filtered `esearch` count queries.
"""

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
from backend.sources.openalex import classify_openalex_discipline, normalize_doi

NCBI_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
EPMC_BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest"

# Common affiliation country strings -> ISO-2 codes for WEIRD geographic analysis
AFFILIATION_COUNTRY_MAP: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\b(USA|U\.S\.A\.|United States|California|Massachusetts|New York|Maryland|Pennsylvania|Texas|Illinois|Michigan|Washington|Connecticut|North Carolina|Stanford|Harvard|Johns Hopkins|Yale|NIH|NIMH)\b", re.I), "US"),
    (re.compile(r"\b(United Kingdom|UK|England|Scotland|Wales|London|Oxford|Cambridge|Edinburgh|Manchester|King's College)\b", re.I), "GB"),
    (re.compile(r"\b(Canada|Toronto|Montreal|McGill|Vancouver|Ontario|Quebec)\b", re.I), "CA"),
    (re.compile(r"\b(Australia|Melbourne|Sydney|Queensland|Brisbane|Monash)\b", re.I), "AU"),
    (re.compile(r"\b(New Zealand|Auckland|Otago)\b", re.I), "NZ"),
    (re.compile(r"\b(Germany|Deutschland|Berlin|Munich|Heidelberg|Hamburg|Tübingen)\b", re.I), "DE"),
    (re.compile(r"\b(Netherlands|Holland|Amsterdam|Utrecht|Leiden|Groningen|Maastricht)\b", re.I), "NL"),
    (re.compile(r"\b(France|Paris|INSERM|Lyon|Marseille)\b", re.I), "FR"),
    (re.compile(r"\b(Switzerland|Zurich|Zürich|Basel|Geneva|Bern)\b", re.I), "CH"),
    (re.compile(r"\b(Sweden|Stockholm|Karolinska|Uppsala|Gothenburg)\b", re.I), "SE"),
    (re.compile(r"\b(Norway|Oslo|Bergen)\b", re.I), "NO"),
    (re.compile(r"\b(Denmark|Copenhagen|Aarhus)\b", re.I), "DK"),
    (re.compile(r"\b(Finland|Helsinki|Turku)\b", re.I), "FI"),
    (re.compile(r"\b(Italy|Rome|Milan|Bologna|Florence|Padua)\b", re.I), "IT"),
    (re.compile(r"\b(Spain|Madrid|Barcelona|Valencia)\b", re.I), "ES"),
    (re.compile(r"\b(Ireland|Dublin|Trinity College)\b", re.I), "IE"),
    (re.compile(r"\b(Belgium|Leuven|Ghent|Brussels)\b", re.I), "BE"),
    (re.compile(r"\b(Austria|Vienna|Innsbruck)\b", re.I), "AT"),
    (re.compile(r"\b(Israel|Tel Aviv|Jerusalem|Haifa)\b", re.I), "IL"),
    (re.compile(r"\b(China|Beijing|Shanghai|Guangzhou|Shenzhen|Hong Kong|Peking)\b", re.I), "CN"),
    (re.compile(r"\b(Japan|Tokyo|Kyoto|Osaka)\b", re.I), "JP"),
    (re.compile(r"\b(South Korea|Republic of Korea|Seoul)\b", re.I), "KR"),
    (re.compile(r"\b(Taiwan|Taipei)\b", re.I), "TW"),
    (re.compile(r"\b(Singapore)\b", re.I), "SG"),
    (re.compile(r"\b(India|Mumbai|Delhi|Bangalore|Bengaluru|NIMHANS)\b", re.I), "IN"),
    (re.compile(r"\b(Brazil|Brasil|São Paulo|Rio de Janeiro)\b", re.I), "BR"),
    (re.compile(r"\b(Mexico|México)\b", re.I), "MX"),
    (re.compile(r"\b(South Africa|Cape Town|Johannesburg|Pretoria)\b", re.I), "ZA"),
    (re.compile(r"\b(Nigeria|Lagos|Ibadan)\b", re.I), "NG"),
    (re.compile(r"\b(Turkey|Türkiye|Istanbul|Ankara)\b", re.I), "TR"),
    (re.compile(r"\b(Iran|Tehran)\b", re.I), "IR"),
    (re.compile(r"\b(Poland|Warsaw|Krakow)\b", re.I), "PL"),
]


def infer_countries_from_affiliations(affiliations: list[str]) -> list[str]:
    countries: list[str] = []
    seen: set[str] = set()
    for aff in affiliations:
        for pat, code in AFFILIATION_COUNTRY_MAP:
            if pat.search(aff):
                if code not in seen:
                    seen.add(code)
                    countries.append(code)
                break
    return countries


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

    head = joined[: int(max_chars * 0.65)]
    tail = joined[-int(max_chars * 0.30) :]
    return f"{head}\n\n[...middle section trimmed for length...]\n\n{tail}"


def parse_pubmed_articles_xml(xml_str: str) -> list[dict[str, Any]]:
    """Parse PubMed efetch XML into normalized metadata dicts with abstracts, countries, PMCIDs, and references."""
    try:
        root = ET.fromstring(xml_str)
    except ET.ParseError:
        return []

    articles: list[dict[str, Any]] = []
    for pa in root.findall(".//PubmedArticle"):
        pmid = strip_xml_text(pa.find(".//MedlineCitation/PMID"))
        title = strip_xml_text(pa.find(".//Article/ArticleTitle")).rstrip(".")
        if not title:
            continue

        # Abstract (supports structured labeled sections)
        abs_parts: list[str] = []
        for ab in pa.findall(".//Article/Abstract/AbstractText"):
            lbl = ab.attrib.get("Label", "").strip()
            txt = strip_xml_text(ab)
            if txt:
                abs_parts.append(f"{lbl}: {txt}" if lbl else txt)
        abstract = " ".join(abs_parts).strip()

        # Publication year
        year: int | None = None
        for yp in (
            ".//Article/Journal/JournalIssue/PubDate/Year",
            ".//Article/ArticleDate/Year",
            ".//Article/Journal/JournalIssue/PubDate/MedlineDate",
        ):
            raw_y = strip_xml_text(pa.find(yp))
            m = re.search(r"(19|20)\d{2}", raw_y)
            if m:
                year = int(m.group(0))
                break

        venue = strip_xml_text(pa.find(".//Article/Journal/Title")) or strip_xml_text(
            pa.find(".//MedlineCitation/MedlineJournalInfo/MedlineTA")
        )

        # Authors + affiliations
        authors: list[str] = []
        affiliations: list[str] = []
        for au in pa.findall(".//Article/AuthorList/Author"):
            last = strip_xml_text(au.find("LastName"))
            fore = strip_xml_text(au.find("ForeName")) or strip_xml_text(au.find("Initials"))
            coll = strip_xml_text(au.find("CollectiveName"))
            if last:
                authors.append(f"{fore} {last}".strip())
            elif coll:
                authors.append(coll)
            for aff in au.findall(".//AffiliationInfo/Affiliation"):
                aff_txt = strip_xml_text(aff)
                if aff_txt:
                    affiliations.append(aff_txt)

        # IDs (DOI, PMCID)
        doi = ""
        pmcid = ""
        for aid in pa.findall(".//PubmedData/ArticleIdList/ArticleId"):
            id_type = (aid.attrib.get("IdType") or "").lower()
            val = strip_xml_text(aid)
            if id_type == "doi" and val:
                doi = normalize_doi(val)
            elif id_type == "pmc" and val:
                pmcid = val.upper()

        # MeSH terms & Publication types
        mesh_terms = [
            strip_xml_text(m)
            for m in pa.findall(".//MedlineCitation/MeshHeadingList/MeshHeading/DescriptorName")
            if strip_xml_text(m)
        ]
        pub_types = [
            strip_xml_text(pt)
            for pt in pa.findall(".//Article/PublicationTypeList/PublicationType")
            if strip_xml_text(pt)
        ]

        # Cited PMIDs from PubMed ReferenceList (goldmine for empirical cross-discipline matrix!)
        ref_pmids: list[str] = []
        for ref_id in pa.findall(".//PubmedData/ReferenceList//ArticleId[@IdType='pubmed']"):
            rval = strip_xml_text(ref_id)
            if rval and rval != pmid:
                ref_pmids.append(f"PMID:{rval}")

        articles.append(
            {
                "pmid": pmid,
                "pmcid": pmcid,
                "doi": doi,
                "title": title,
                "abstract": abstract,
                "year": year,
                "venue": venue,
                "authors": authors[:6],
                "author_countries": infer_countries_from_affiliations(affiliations),
                "mesh_terms": mesh_terms[:12],
                "pub_types": pub_types,
                "referenced_work_ids": list(dict.fromkeys(ref_pmids))[:35],
            }
        )
    return articles


class EuropePMCClient:
    """Unified scholarly biomedical/interdisciplinary client backed by NCBI E-utilities + Europe PMC fallback."""

    def __init__(self, cache_dir: Path | None = None) -> None:
        self.cache_dir = Path(cache_dir or (settings.cache_dir / "pubmed"))
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self._headers = {"User-Agent": "NosologyAtlas/0.1 (research synthesis tool)"}
        # Polite pacing for NCBI E-utilities (strict <=3 req/sec without key, <=10 req/sec with key)
        self._ncbi_lock = asyncio.Semaphore(1 if not settings.pubmed_api_key.strip() else 4)

    def _cache_file(self, key: str, ext: str = "json") -> Path:
        digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
        return self.cache_dir / f"{digest[:24]}.{ext}"

    def _ncbi_params(self, extra: dict[str, Any]) -> dict[str, Any]:
        params = dict(extra)
        if settings.pubmed_api_key.strip():
            params["api_key"] = settings.pubmed_api_key.strip()
        if settings.openalex_mailto.strip():
            params["email"] = settings.openalex_mailto.strip()
        params["tool"] = "NosologyAtlas"
        return params

    async def _ncbi_get(self, client: httpx.AsyncClient, endpoint: str, params: dict[str, Any]) -> httpx.Response:
        delay = 0.42 if not settings.pubmed_api_key.strip() else 0.14
        last_err: Exception | None = None
        for attempt in range(3):
            try:
                r = await client.get(f"{NCBI_BASE}/{endpoint}", params=self._ncbi_params(params))
                if r.status_code == 429:
                    await asyncio.sleep(1.4 * (attempt + 1))
                    continue
                r.raise_for_status()
                await asyncio.sleep(delay)
                return r
            except Exception as exc:
                last_err = exc
                if attempt < 2:
                    await asyncio.sleep(1.0 * (attempt + 1))
        raise RuntimeError(f"NCBI request failed ({endpoint}): {last_err}")

    async def search_pubmed(self, query: str, *, retmax: int = 12, sort: str = "relevance") -> list[dict[str, Any]]:
        """Search NCBI PubMed via esearch + efetch XML and return rich parsed article dicts."""
        cache_path = self._cache_file(f"ncbi_pubmed_v2|{query}|{retmax}|{sort}", "json")
        if cache_path.exists():
            return json.loads(cache_path.read_text(encoding="utf-8"))

        async with self._ncbi_lock:
            async with httpx.AsyncClient(timeout=25.0, headers=self._headers) as client:
                try:
                    sr = await self._ncbi_get(
                        client,
                        "esearch.fcgi",
                        {
                            "db": "pubmed",
                            "term": query,
                            "retmode": "json",
                            "retmax": min(retmax, 30),
                            "sort": sort,
                        },
                    )
                    id_list = list(((sr.json().get("esearchresult") or {}).get("idlist")) or [])
                    if not id_list:
                        return []
                    fr = await self._ncbi_get(
                        client,
                        "efetch.fcgi",
                        {
                            "db": "pubmed",
                            "id": ",".join(id_list),
                            "retmode": "xml",
                        },
                    )
                    parsed = parse_pubmed_articles_xml(fr.text)
                    tmp = cache_path.with_suffix(".tmp")
                    tmp.write_text(json.dumps(parsed, ensure_ascii=False), encoding="utf-8")
                    tmp.replace(cache_path)
                    return parsed
                except Exception:
                    return []

    async def fetch_pubmed_decade_counts(self, term: str) -> dict[int, int]:
        """Fetch real PubMed publication counts per decade (1960s–2020s) as a zero-key timeline."""
        cache_path = self._cache_file(f"ncbi_decades|{term}", "json")
        if cache_path.exists():
            raw = json.loads(cache_path.read_text(encoding="utf-8"))
            return {int(k): int(v) for k, v in raw.items()}

        decades = [
            (1965, "1950", "1969"),
            (1975, "1970", "1979"),
            (1985, "1980", "1989"),
            (1995, "1990", "1999"),
            (2005, "2000", "2009"),
            (2015, "2010", "2019"),
            (2023, "2020", "2029"),
        ]
        counts: dict[int, int] = {}
        async with httpx.AsyncClient(timeout=20.0, headers=self._headers) as client:
            for rep_year, y1, y2 in decades:
                async with self._ncbi_lock:
                    try:
                        r = await self._ncbi_get(
                            client,
                            "esearch.fcgi",
                            {
                                "db": "pubmed",
                                "term": f'"{term}"[Title/Abstract] AND ("{y1}"[PDAT] : "{y2}"[PDAT])',
                                "retmode": "json",
                                "retmax": 0,
                            },
                        )
                        cnt = int(((r.json().get("esearchresult") or {}).get("count")) or 0)
                        if cnt > 0:
                            counts[rep_year] = cnt
                    except Exception:
                        pass
        if counts:
            tmp = cache_path.with_suffix(".tmp")
            tmp.write_text(json.dumps(counts), encoding="utf-8")
            tmp.replace(cache_path)
        return counts

    async def resolve_pmid_disciplines(self, pmid_keys: list[str], max_ids: int = 160) -> dict[str, str]:
        """Batch-resolve `PMID:12345` reference IDs into primary disciplines using NCBI PubMed efetch."""
        clean_pmids = [
            k.split(":", 1)[1]
            for k in dict.fromkeys(pmid_keys)
            if k.startswith("PMID:") and k.split(":", 1)[1].isdigit()
        ][:max_ids]
        if not clean_pmids:
            return {}

        cache_path = self._cache_file("ncbi_ref_disc_v3|" + ",".join(sorted(clean_pmids)), "json")
        if cache_path.exists():
            return json.loads(cache_path.read_text(encoding="utf-8"))

        resolved: dict[str, str] = {}
        batch_size = 50
        async with httpx.AsyncClient(timeout=30.0, headers=self._headers) as client:
            for start in range(0, len(clean_pmids), batch_size):
                batch = clean_pmids[start : start + batch_size]
                async with self._ncbi_lock:
                    try:
                        r = await self._ncbi_get(
                            client,
                            "efetch.fcgi",
                            {"db": "pubmed", "id": ",".join(batch), "retmode": "xml"},
                        )
                        for art in parse_pubmed_articles_xml(r.text):
                            syn = {
                                "title": art["title"],
                                "primary_topic": {"display_name": " ".join(art.get("mesh_terms") or [])},
                                "topics": [],
                                "primary_location": {"source": {"display_name": art.get("venue") or ""}},
                            }
                            disc, _ = classify_openalex_discipline(
                                syn, allow_unclassified=True, use_track_hint=False
                            )
                            resolved[f"PMID:{art['pmid']}"] = disc
                    except Exception:
                        pass

        if resolved:
            tmp = cache_path.with_suffix(".tmp")
            tmp.write_text(json.dumps(resolved), encoding="utf-8")
            tmp.replace(cache_path)
        return resolved

    async def search_europepmc_core(
        self,
        query: str,
        *,
        page_size: int = 50,
        sort: str = "CITED desc",
    ) -> list[dict[str, Any]]:
        """High-throughput, zero-budget-cap Europe PMC REST search returning normalized article dicts.

        Includes real `citedByCount`, full `abstractText`, `pmcid`, `pmid`, `doi`, MeSH headings,
        publication types, open-access status, and inferred author countries.
        """
        capped = min(max(1, page_size), 100)
        cache_path = self._cache_file(f"epmc_core_v1|{query}|{capped}|{sort}", "json")
        if cache_path.exists():
            return json.loads(cache_path.read_text(encoding="utf-8"))

        params = {
            "query": query,
            "resultType": "core",
            "format": "json",
            "pageSize": capped,
            "sort": sort,
        }
        raw_results: list[dict[str, Any]] = []
        async with httpx.AsyncClient(timeout=22.0, headers=self._headers) as client:
            for attempt in range(3):
                try:
                    resp = await client.get(f"{EPMC_BASE}/search", params=params)
                    if resp.status_code == 429:
                        await asyncio.sleep(1.0 * (attempt + 1))
                        continue
                    resp.raise_for_status()
                    raw_results = list((resp.json().get("resultList") or {}).get("result") or [])
                    break
                except Exception:
                    if attempt < 2:
                        await asyncio.sleep(0.8 * (attempt + 1))

        parsed: list[dict[str, Any]] = []
        for item in raw_results:
            title = str(item.get("title") or "").strip().rstrip(".")
            if not title:
                continue
            abstract = re.sub(r"<[^>]+>", " ", str(item.get("abstractText") or "")).strip()
            abstract = re.sub(r"\s+", " ", abstract)
            pmid = str(item.get("pmid") or "").strip()
            pmcid = str(item.get("pmcid") or "").strip().upper()
            doi = normalize_doi(item.get("doi"))
            venue = str(
                item.get("journalTitle")
                or ((item.get("journalInfo") or {}).get("journal") or {}).get("title")
                or ""
            ).strip()
            year_raw = item.get("pubYear")
            year: int | None = None
            if year_raw and str(year_raw).isdigit():
                year = int(str(year_raw))

            authors: list[str] = []
            affiliations: list[str] = []
            if item.get("affiliation"):
                affiliations.append(str(item["affiliation"]))
            for au in ((item.get("authorList") or {}).get("author") or [])[:6]:
                full = str(au.get("fullName") or au.get("collectiveName") or "").strip()
                if full:
                    authors.append(full)
                for ad in (au.get("authorAffiliationDetailsList") or {}).get("authorAffiliation") or []:
                    aff_s = str(ad.get("affiliation") or "").strip()
                    if aff_s:
                        affiliations.append(aff_s)

            mesh_terms = [
                str(mh.get("descriptorName") or "").strip()
                for mh in ((item.get("meshHeadingList") or {}).get("meshHeading") or [])[:12]
                if mh.get("descriptorName")
            ]
            pub_types = [
                str(pt).strip()
                for pt in ((item.get("pubTypeList") or {}).get("pubType") or [])
                if pt
            ]
            parsed.append(
                {
                    "pmid": pmid,
                    "pmcid": pmcid,
                    "doi": doi,
                    "title": title,
                    "abstract": abstract,
                    "year": year,
                    "venue": venue,
                    "authors": authors[:6],
                    "author_countries": infer_countries_from_affiliations(affiliations),
                    "mesh_terms": mesh_terms,
                    "pub_types": pub_types,
                    "citation_count": int(item.get("citedByCount") or 0),
                    "is_open_access": str(item.get("isOpenAccess") or "").upper() == "Y" or bool(pmcid),
                    "referenced_work_ids": [],
                }
            )

        if parsed:
            tmp = cache_path.with_suffix(".tmp")
            tmp.write_text(json.dumps(parsed, ensure_ascii=False), encoding="utf-8")
            tmp.replace(cache_path)
        return parsed

    async def fetch_europepmc_references(
        self,
        pmid: str,
        *,
        page_size: int = 35,
    ) -> tuple[list[str], dict[str, str]]:
        """Fetch cited references for a PMID from Europe PMC and classify each reference's discipline directly."""
        clean_pmid = pmid.strip()
        if not clean_pmid or not clean_pmid.isdigit():
            return [], {}
        raw_cache_path = self._cache_file(f"epmc_refs_raw_v1|{clean_pmid}|{page_size}", "json")
        raw_refs: list[dict[str, str]] = []
        if raw_cache_path.exists():
            raw_refs = list(json.loads(raw_cache_path.read_text(encoding="utf-8")) or [])
        else:
            async with httpx.AsyncClient(timeout=15.0, headers=self._headers) as client:
                try:
                    resp = await client.get(
                        f"{EPMC_BASE}/MED/{clean_pmid}/references",
                        params={"format": "json", "pageSize": min(page_size, 50)},
                    )
                    if resp.status_code == 200:
                        refs = ((resp.json().get("referenceList") or {}).get("reference")) or []
                        for r in refs:
                            rid = str(r.get("id") or "").strip()
                            if not rid:
                                continue
                            raw_refs.append(
                                {
                                    "id": rid,
                                    "title": str(r.get("title") or "").strip(),
                                    "journal": str(r.get("journalAbbreviation") or "").strip(),
                                }
                            )
                except Exception:
                    pass
            tmp = raw_cache_path.with_suffix(".tmp")
            tmp.write_text(json.dumps(raw_refs, ensure_ascii=False), encoding="utf-8")
            tmp.replace(raw_cache_path)

        ref_ids: list[str] = []
        disc_map: dict[str, str] = {}
        for r in raw_refs:
            key = f"PMID:{r['id']}"
            if key not in disc_map:
                rjournal = r.get("journal") or ""
                syn = {
                    "title": r.get("title") or "",
                    "primary_topic": {"display_name": rjournal},
                    "topics": [],
                    "primary_location": {"source": {"display_name": rjournal}},
                }
                disc, _ = classify_openalex_discipline(
                    syn, allow_unclassified=True, use_track_hint=False
                )
                disc_map[key] = disc
                ref_ids.append(key)
        return ref_ids, disc_map

    async def resolve_epmc_references_for_papers(
        self,
        papers: list[Any],
        *,
        max_papers: int = 48,
        refs_per_paper: int = 30,
    ) -> dict[str, str]:
        """Populate empirical cited references across all 17 disciplines via Europe PMC /references."""
        from collections import defaultdict as _dd

        by_disc: dict[str, list[Any]] = _dd(list)
        for p in papers:
            if getattr(p, "pmid", "") and str(p.pmid).isdigit():
                by_disc[p.primary_discipline].append(p)
        for lst in by_disc.values():
            lst.sort(key=lambda x: (-int(getattr(x, "citation_count", 0) or 0), -(getattr(x, "year", 0) or 0)))

        # Round-robin pick up to max_papers across all represented disciplines
        chosen: list[Any] = []
        queues = list(by_disc.values())
        idx = 0
        while queues and len(chosen) < max_papers:
            q = queues[idx % len(queues)]
            if not q:
                queues.pop(idx % len(queues))
                continue
            chosen.append(q.pop(0))
            idx += 1

        sem = asyncio.Semaphore(6)
        combined_disc_map: dict[str, str] = {}

        async def _one(p: Any) -> None:
            async with sem:
                rids, dmap = await self.fetch_europepmc_references(str(p.pmid), page_size=refs_per_paper)
                if rids:
                    existing = set(p.referenced_work_ids)
                    for rid in rids:
                        if rid not in existing:
                            p.referenced_work_ids.append(rid)
                            existing.add(rid)
                    combined_disc_map.update(dmap)

        await asyncio.gather(*(_one(p) for p in chosen))
        return combined_disc_map

    async def search(self, query: str, *, page_size: int = 12) -> list[dict[str, Any]]:
        """Compatibility wrapper: searches Europe PMC if reachable, silently returning [] on network error."""
        cache_path = self._cache_file(f"epmc_search|{query}|{page_size}", "json")
        if cache_path.exists():
            return json.loads(cache_path.read_text(encoding="utf-8"))
        params = {
            "query": query,
            "resultType": "core",
            "format": "json",
            "pageSize": min(page_size, 25),
            "sort": "CITED desc",
        }
        async with httpx.AsyncClient(timeout=10.0, headers=self._headers) as client:
            try:
                resp = await client.get(f"{EPMC_BASE}/search", params=params)
                resp.raise_for_status()
                results = list((resp.json().get("resultList") or {}).get("result") or [])
                tmp = cache_path.with_suffix(".tmp")
                tmp.write_text(json.dumps(results, ensure_ascii=False), encoding="utf-8")
                tmp.replace(cache_path)
                return results
            except Exception:
                return []

    async def lookup_pmcid_by_doi(self, doi: str) -> str:
        if not doi:
            return ""
        arts = await self.search_pubmed(f'"{doi}"[DOI]', retmax=1)
        if arts and arts[0].get("pmcid"):
            return str(arts[0]["pmcid"])
        return ""

    async def fetch_full_text(self, pmcid: str, max_chars: int = 18000) -> str:
        """Download and parse open-access full-text JATS XML via Europe PMC (fast) with NCBI PMC fallback."""
        clean_id = pmcid.strip().upper()
        if not clean_id:
            return ""
        if not clean_id.startswith("PMC"):
            clean_id = f"PMC{clean_id}"

        cache_path = self._cache_file(f"fulltext|{clean_id}", "txt")
        if cache_path.exists():
            return cache_path.read_text(encoding="utf-8")[:max_chars]

        # Primary (fast, no 3 req/sec lock): Europe PMC fullTextXML
        async with httpx.AsyncClient(timeout=14.0, headers=self._headers) as client:
            try:
                resp = await client.get(f"{EPMC_BASE}/{clean_id}/fullTextXML")
                if resp.status_code == 200 and "<body" in resp.text:
                    parsed = parse_pmc_fulltext_xml(resp.text, max_chars=max_chars)
                    if len(parsed) > 400:
                        tmp = cache_path.with_suffix(".tmp")
                        tmp.write_text(parsed, encoding="utf-8")
                        tmp.replace(cache_path)
                        return parsed
            except Exception:
                pass

        # Fallback: official NCBI PMC efetch full-text XML via paced _ncbi_get()
        async with self._ncbi_lock:
            async with httpx.AsyncClient(timeout=25.0, headers=self._headers) as client:
                try:
                    resp = await self._ncbi_get(
                        client,
                        "efetch.fcgi",
                        {"db": "pmc", "id": clean_id, "retmode": "xml"},
                    )
                    if resp.status_code == 200 and "<body" in resp.text:
                        parsed = parse_pmc_fulltext_xml(resp.text, max_chars=max_chars)
                        if len(parsed) > 400:
                            tmp = cache_path.with_suffix(".tmp")
                            tmp.write_text(parsed, encoding="utf-8")
                            tmp.replace(cache_path)
                            return parsed
                except Exception:
                    pass
        return ""
