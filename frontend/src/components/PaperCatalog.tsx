import { useMemo, useState } from 'react';
import {
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  Download,
  ExternalLink,
  LayoutGrid,
  RotateCcw,
  Search,
  Table2,
} from 'lucide-react';
import type { PaperExtraction, PaperRecord } from '../types';
import {
  APPROACH_META,
  APPROACH_ORDER,
  DISCIPLINE_META,
  EPISTEMIC_TIER_META,
  formatStudyDesign,
  getApproachForDiscipline,
  getDisciplineMeta,
  resolvePaperLinks,
} from '../utils/format';

interface PaperCatalogProps {
  papers: PaperRecord[];
  extractions: PaperExtraction[];
  highlightedPaperId?: string | null;
}

type SortKey =
  | 'extracted_first'
  | 'relevance_desc'
  | 'citations_desc'
  | 'year_desc'
  | 'year_asc'
  | 'discipline'
  | 'epistemic_tier'
  | 'title_asc';

const RELEVANCE_TIER_META: Record<
  string,
  { label: string; short: string; cls: string; order: number }
> = {
  core_primary: { label: 'Primary Focus', short: 'Primary', cls: 'rel-core', order: 1 },
  comorbidity_interface: { label: 'Comorbidity / Interface', short: 'Comorbidity', cls: 'rel-comorb', order: 2 },
  manifestation_subtopic: { label: 'Manifestation / Subtopic', short: 'Subtopic', cls: 'rel-subtopic', order: 3 },
  background_conceptual: { label: 'Background Conceptual', short: 'Conceptual', cls: 'rel-bg', order: 4 },
  peripheral_off_topic: { label: 'Peripheral / Off-Topic', short: 'Off-Topic', cls: 'rel-offtopic', order: 5 },
};

const WEIRD_ISO = new Set([
  'US', 'CA', 'GB', 'IE', 'AU', 'NZ', 'DE', 'FR', 'NL', 'BE', 'LU',
  'CH', 'AT', 'SE', 'NO', 'DK', 'FI', 'IS', 'ES', 'PT', 'IT', 'GR', 'IL',
]);

function geoBucket(paper: PaperRecord): 'weird' | 'non_weird' | 'unknown' {
  if (!paper.author_countries || paper.author_countries.length === 0) return 'unknown';
  return WEIRD_ISO.has(paper.author_countries[0].toUpperCase()) ? 'weird' : 'non_weird';
}

function getPaperCanonicalDesign(paper: PaperRecord, ext?: PaperExtraction): string {
  if (paper.canonical_design) return paper.canonical_design;
  const raw = ext ? ext.study_design : paper.study_type_hint;
  const s = (raw || '').trim().toLowerCase().replace(/[-\s]+/g, '_');
  if (s.includes('meta_anal') || s.includes('umbrella')) return 'meta_analysis';
  if (s.includes('systematic') || s.includes('scoping') || s.includes('cochrane')) return 'systematic_review';
  if (s.includes('rct') || s.includes('random') || s.includes('clinical_trial')) return 'rct';
  if (s.includes('gwas') || s.includes('genet') || s.includes('genom') || s.includes('twin')) return 'genetics_gwas';
  if (s.includes('neuroimag') || s.includes('mri') || s.includes('eeg') || s.includes('pet')) return 'neuroimaging';
  if (s.includes('cohort') || s.includes('epidemiol') || s.includes('longitudinal') || s.includes('survey')) return 'epidemiological_cohort';
  if (s.includes('qualitat') || s.includes('ethnograph') || s.includes('interview')) return 'qualitative';
  if (s.includes('philosoph') || s.includes('concept') || s.includes('epistem')) return 'philosophical_conceptual';
  if (s.includes('histor')) return 'historical';
  if (s.includes('guideline') || s.includes('consensus')) return 'clinical_guideline';
  return 'review_or_commentary';
}

function isMetaOrSystematic(paper: PaperRecord, ext?: PaperExtraction): boolean {
  const d = getPaperCanonicalDesign(paper, ext);
  if (d === 'meta_analysis' || d === 'systematic_review') return true;
  const t = (paper.title || '').toLowerCase();
  return t.includes('meta-analysis') || t.includes('meta analysis') || t.includes('systematic review') || t.includes('umbrella review');
}

function formatCitationCount(paper: PaperRecord, compact = false): string {
  if (paper.citation_count > 0) {
    return compact ? paper.citation_count.toLocaleString() : `${paper.citation_count.toLocaleString()} citations`;
  }
  const isRefEntry = !paper.doi && !paper.pmid && (paper.url || '').includes('plato.stanford.edu');
  if (isRefEntry) return compact ? 'Ref.' : 'Reference entry';
  if (paper.year && paper.year >= 2025) return compact ? '0' : '0 citations (recent)';
  return compact ? '—' : 'Unindexed cites';
}

function downloadBlob(filename: string, content: string, mime: string) {
  const blob = new Blob([content], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  a.click();
  URL.revokeObjectURL(url);
}

export function PaperCatalog({ papers, extractions, highlightedPaperId }: PaperCatalogProps) {
  const [query, setQuery] = useState('');
  const [approachFilter, setApproachFilter] = useState('all');
  const [discFilter, setDiscFilter] = useState('all');
  const [relFilter, setRelFilter] = useState('all');
  const [hideOffTopic, setHideOffTopic] = useState(true);
  const [tierFilter, setTierFilter] = useState('all');
  const [designFilter, setDesignFilter] = useState('all');
  const [eraFilter, setEraFilter] = useState('all');
  const [geoFilter, setGeoFilter] = useState('all');
  const [depthFilter, setDepthFilter] = useState('all');
  const [metaOnly, setMetaOnly] = useState(false);
  const [sortBy, setSortBy] = useState<SortKey>('extracted_first');
  const [viewMode, setViewMode] = useState<'cards' | 'table'>('cards');
  const [pageSize, setPageSize] = useState<number>(25);
  const [pageIdx, setPageIdx] = useState<number>(1);
  const [expandedAbstracts, setExpandedAbstracts] = useState<Record<string, boolean>>({});

  const extMap = useMemo(() => new Map(extractions.map((e) => [e.paper_id, e])), [extractions]);

  // Live facet counts for approach, discipline, relevance, and design selectors
  const { approachCounts, discCounts } = useMemo(() => {
    const aCounts: Record<string, number> = {};
    const dCounts: Record<string, number> = {};
    for (const p of papers) {
      dCounts[p.primary_discipline] = (dCounts[p.primary_discipline] || 0) + 1;
      const ap = getApproachForDiscipline(p.primary_discipline);
      aCounts[ap] = (aCounts[ap] || 0) + 1;
    }
    return { approachCounts: aCounts, discCounts: dCounts };
  }, [papers]);

  const relCounts = useMemo(() => {
    const counts: Record<string, number> = {};
    for (const p of papers) {
      const rt = p.relevance_tier || 'core_primary';
      counts[rt] = (counts[rt] || 0) + 1;
    }
    return counts;
  }, [papers]);

  const offTopicTotal = relCounts.peripheral_off_topic || 0;
  const primaryTotal = relCounts.core_primary || 0;

  const designCounts = useMemo(() => {
    const counts: Record<string, number> = {};
    for (const p of papers) {
      const d = getPaperCanonicalDesign(p, extMap.get(p.id));
      counts[d] = (counts[d] || 0) + 1;
    }
    return Object.entries(counts).sort((a, b) => b[1] - a[1]);
  }, [papers, extMap]);

  const metaTotal = useMemo(
    () => papers.filter((p) => isMetaOrSystematic(p, extMap.get(p.id))).length,
    [papers, extMap]
  );

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    const list = papers.filter((p) => {
      const ext = extMap.get(p.id);
      const rt = p.relevance_tier || 'core_primary';
      if (p.id !== highlightedPaperId) {
        if (relFilter !== 'all') {
          if (rt !== relFilter) return false;
        } else if (hideOffTopic && rt === 'peripheral_off_topic' && primaryTotal > 0) {
          return false;
        }
      }
      if (metaOnly && !isMetaOrSystematic(p, ext)) return false;
      if (approachFilter !== 'all' && getApproachForDiscipline(p.primary_discipline) !== approachFilter) {
        return false;
      }
      if (discFilter !== 'all' && p.primary_discipline !== discFilter) return false;
      if (tierFilter === 'scanned_only') {
        if (ext) return false;
      } else if (tierFilter !== 'all' && ext?.epistemic_tier !== tierFilter) {
        return false;
      }
      if (designFilter !== 'all') {
        const d = getPaperCanonicalDesign(p, ext);
        if (d !== designFilter) return false;
      }
      if (eraFilter !== 'all') {
        const y = p.year ?? 0;
        if (eraFilter === '2020_plus' && y < 2020) return false;
        if (eraFilter === '2010_2019' && (y < 2010 || y > 2019)) return false;
        if (eraFilter === '2000_2009' && (y < 2000 || y > 2009)) return false;
        if (eraFilter === 'pre_2000' && (y === 0 || y >= 2000)) return false;
      }
      if (geoFilter !== 'all' && geoBucket(p) !== geoFilter) return false;
      if (depthFilter === 'deep_extracted' && !ext) return false;
      if (depthFilter === 'full_text' && p.text_depth !== 'full_text') return false;
      if (depthFilter === 'has_quotes') {
        if (!ext || !ext.verbatim_excerpts.some((vq) => vq.verified)) return false;
      }
      if (depthFilter === 'abstract_only' && p.text_depth !== 'abstract_only') return false;
      if (q) {
        const quotesText = ext ? ext.verbatim_excerpts.map((vq) => vq.quote).join(' ') : '';
        const findingsText = ext ? ext.key_findings.map((f) => f.claim).join(' ') : '';
        const hay = `${p.id} ${p.title} ${p.venue} ${p.doi} ${p.authors.join(' ')} ${p.abstract} ${quotesText} ${findingsText}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    const tierRank: Record<string, number> = {
      mainstream_consensus: 1,
      active_debate: 2,
      heterodox_minority: 3,
      fringe_or_discredited: 4,
      historical: 5,
    };

    list.sort((a, b) => {
      if (a.id === highlightedPaperId) return -1;
      if (b.id === highlightedPaperId) return 1;
      const extA = extMap.get(a.id);
      const extB = extMap.get(b.id);
      const relA = a.relevance_score ?? 75;
      const relB = b.relevance_score ?? 75;
      switch (sortBy) {
        case 'extracted_first': {
          const exDiff = (extB ? 1 : 0) - (extA ? 1 : 0);
          if (exDiff !== 0) return exDiff;
          const relTierDiff =
            (RELEVANCE_TIER_META[a.relevance_tier || 'core_primary']?.order ?? 3) -
            (RELEVANCE_TIER_META[b.relevance_tier || 'core_primary']?.order ?? 3);
          if (relTierDiff !== 0) return relTierDiff;
          return b.citation_count - a.citation_count;
        }
        case 'relevance_desc':
          return relB - relA || b.citation_count - a.citation_count;
        case 'citations_desc':
          return b.citation_count - a.citation_count;
        case 'year_desc':
          return (b.year ?? -9999) - (a.year ?? -9999) || b.citation_count - a.citation_count;
        case 'year_asc':
          return (a.year ?? 9999) - (b.year ?? 9999) || b.citation_count - a.citation_count;
        case 'discipline':
          return (
            a.primary_discipline.localeCompare(b.primary_discipline) ||
            relB - relA ||
            b.citation_count - a.citation_count
          );
        case 'epistemic_tier': {
          const rA = extA ? tierRank[extA.epistemic_tier] ?? 9 : 10;
          const rB = extB ? tierRank[extB.epistemic_tier] ?? 9 : 10;
          return rA - rB || b.citation_count - a.citation_count;
        }
        case 'title_asc':
          return a.title.localeCompare(b.title);
        default:
          return b.citation_count - a.citation_count;
      }
    });

    return list;
  }, [
    papers,
    extMap,
    query,
    relFilter,
    hideOffTopic,
    primaryTotal,
    metaOnly,
    approachFilter,
    discFilter,
    tierFilter,
    designFilter,
    eraFilter,
    geoFilter,
    depthFilter,
    sortBy,
    highlightedPaperId,
  ]);

  const effectiveSize = pageSize === 0 ? Math.max(1, filtered.length) : pageSize;
  const totalPages = Math.max(1, Math.ceil(filtered.length / effectiveSize));
  const safePage = Math.min(pageIdx, totalPages);
  const pageSlice = filtered.slice((safePage - 1) * effectiveSize, safePage * effectiveSize);

  const hasActiveFilters =
    Boolean(query.trim()) ||
    metaOnly ||
    relFilter !== 'all' ||
    !hideOffTopic ||
    approachFilter !== 'all' ||
    discFilter !== 'all' ||
    tierFilter !== 'all' ||
    designFilter !== 'all' ||
    eraFilter !== 'all' ||
    geoFilter !== 'all' ||
    depthFilter !== 'all';

  const resetFilters = () => {
    setQuery('');
    setMetaOnly(false);
    setRelFilter('all');
    setHideOffTopic(true);
    setApproachFilter('all');
    setDiscFilter('all');
    setTierFilter('all');
    setDesignFilter('all');
    setEraFilter('all');
    setGeoFilter('all');
    setDepthFilter('all');
    setPageIdx(1);
  };

  const handleExportCsv = () => {
    const header = [
      'paper_id',
      'title',
      'authors',
      'year',
      'venue',
      'discipline',
      'study_design',
      'epistemic_tier',
      'deep_extracted',
      'text_depth',
      'citations',
      'geography',
      'doi',
      'url',
    ];
    const esc = (v: unknown) => `"${String(v ?? '').replace(/"/g, '""')}"`;
    const rows = filtered.map((p) => {
      const ext = extMap.get(p.id);
      return [
        p.id,
        p.title,
        p.authors.join('; '),
        p.year ?? '',
        p.venue,
        p.primary_discipline,
        ext ? ext.study_design : p.study_type_hint,
        ext ? ext.epistemic_tier : 'metadata_scanned',
        ext ? 'yes' : 'no',
        p.text_depth,
        p.citation_count,
        geoBucket(p),
        p.doi,
        p.url,
      ]
        .map(esc)
        .join(',');
    });
    downloadBlob(
      `${papers[0]?.diagnosis_id || 'bibliography'}-filtered.csv`,
      [header.join(','), ...rows].join('\n'),
      'text/csv;charset=utf-8'
    );
  };

  const handleExportFilteredBib = () => {
    const entries = filtered.map((p) => {
      const key = p.id.replace(/[^A-Za-z0-9]/g, '');
      const authors = p.authors.join(' and ') || 'Unknown';
      return (
        `@article{${key},\n` +
        `  title = {${p.title.replace(/[{}]/g, '')}},\n` +
        `  author = {${authors.replace(/[{}]/g, '')}},\n` +
        `  year = {${p.year ?? ''}},\n` +
        `  journal = {${(p.venue || '').replace(/[{}]/g, '')}},\n` +
        (p.doi ? `  doi = {${p.doi}},\n` : '') +
        (p.url ? `  url = {${p.url}},\n` : '') +
        `}`
      );
    });
    downloadBlob(
      `${papers[0]?.diagnosis_id || 'bibliography'}-filtered.bib`,
      entries.join('\n\n') + '\n',
      'application/x-bibtex;charset=utf-8'
    );
  };

  const extractedTotal = extractions.length;
  const fullTextTotal = papers.filter((p) => p.text_depth === 'full_text').length;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
      {/* Summary + Multi-Facet Control Panel */}
      <div className="bib-controls-card">
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10, alignItems: 'center', justifyContent: 'space-between' }}>
          <div className="search-box" style={{ flex: '1 1 280px', maxWidth: 460 }}>
            <Search size={15} className="search-icon" />
            <input
              id="bib-search-input"
              className="input-field"
              placeholder="Search ID, title, author, venue, DOI, abstract, or verified quote…"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
            />
          </div>

          <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8, alignItems: 'center' }}>
            <label style={{ display: 'inline-flex', alignItems: 'center', gap: 6, fontSize: 12, color: 'var(--muted)' }}>
              Sort:
              <select
                id="bib-sort-select"
                className="select-field"
                value={sortBy}
                onChange={(e) => setSortBy(e.target.value as SortKey)}
              >
                <option value="extracted_first">Deep Extracted First</option>
                <option value="relevance_desc">Primary Relevance Score</option>
                <option value="citations_desc">Most Cited</option>
                <option value="year_desc">Newest First</option>
                <option value="year_asc">Oldest First</option>
                <option value="discipline">Discipline</option>
                <option value="epistemic_tier">Epistemic Tier</option>
                <option value="title_asc">Title (A–Z)</option>
              </select>
            </label>

            <div className="segmented" aria-label="Bibliography display layout">
              <button
                type="button"
                className={viewMode === 'cards' ? 'active' : ''}
                onClick={() => setViewMode('cards')}
                title="Detailed card view"
              >
                <LayoutGrid size={13} style={{ verticalAlign: -2, marginRight: 4 }} />
                Cards
              </button>
              <button
                type="button"
                className={viewMode === 'table' ? 'active' : ''}
                onClick={() => setViewMode('table')}
                title="Compact sortable table view"
              >
                <Table2 size={13} style={{ verticalAlign: -2, marginRight: 4 }} />
                Table
              </button>
            </div>

            <button
              type="button"
              className="btn btn-sm"
              onClick={handleExportCsv}
              title="Download currently filtered works as CSV"
            >
              <Download size={12} /> CSV
            </button>
            <button
              type="button"
              className="btn btn-sm"
              onClick={handleExportFilteredBib}
              title="Download currently filtered works as BibTeX"
            >
              <Download size={12} /> .bib
            </button>
          </div>
        </div>

        {/* Multi-Facet Dropdown Row */}
        <div className="bib-facet-row">
          {offTopicTotal > 0 && primaryTotal > 0 && (
            <button
              type="button"
              id="btn-bib-hide-offtopic"
              className={`meta-only-pill ${hideOffTopic && relFilter === 'all' ? 'active' : ''}`}
              onClick={() => {
                setRelFilter('all');
                setHideOffTopic((v) => !v);
              }}
              title="Hide peripheral/off-topic works flagged by Agent 2.5 primary relevance triage"
            >
              {hideOffTopic && relFilter === 'all'
                ? `Off-Topic Hidden (${offTopicTotal})`
                : `Show All (+${offTopicTotal} Off-Topic)`}
            </button>
          )}

          <button
            type="button"
            id="btn-bib-meta-only"
            className={`meta-only-pill ${metaOnly ? 'active' : ''}`}
            onClick={() => setMetaOnly((v) => !v)}
            title="Show only meta-analyses, umbrella reviews, and systematic reviews"
          >
            Meta-Analyses Only ({metaTotal})
          </button>

          <select
            id="bib-relevance-select"
            className="select-field"
            aria-label="Filter by primary relevance"
            value={relFilter}
            onChange={(e) => setRelFilter(e.target.value)}
          >
            <option value="all">All Relevance Tiers</option>
            {Object.entries(RELEVANCE_TIER_META).map(([k, v]) => (
              <option key={k} value={k}>
                {v.label} ({relCounts[k] || 0})
              </option>
            ))}
          </select>

          <select
            id="bib-approach-select"
            className="select-field"
            aria-label="Filter by broad epistemic approach"
            value={approachFilter}
            onChange={(e) => {
              const nextApp = e.target.value;
              setApproachFilter(nextApp);
              if (nextApp !== 'all' && discFilter !== 'all' && getApproachForDiscipline(discFilter) !== nextApp) {
                setDiscFilter('all');
              }
              setPageIdx(1);
            }}
          >
            <option value="all">All 4 Approaches ({papers.length})</option>
            {APPROACH_ORDER.map((ap) => (
              <option key={ap} value={ap}>
                {APPROACH_META[ap].short} ({approachCounts[ap] || 0})
              </option>
            ))}
          </select>

          <select
            id="bib-discipline-select"
            className="select-field"
            aria-label="Filter by granular discipline"
            value={discFilter}
            onChange={(e) => {
              setDiscFilter(e.target.value);
              setPageIdx(1);
            }}
          >
            <option value="all">
              {approachFilter === 'all' ? `All 17 Disciplines (${papers.length})` : `All in ${APPROACH_META[approachFilter as keyof typeof APPROACH_META]?.short || approachFilter}`}
            </option>
            {Object.entries(DISCIPLINE_META)
              .filter(([, v]) => approachFilter === 'all' || v.approach === approachFilter)
              .map(([k, v]) => (
                <option key={k} value={k}>
                  {v.short} ({discCounts[k] || 0})
                </option>
              ))}
          </select>

          <select
            className="select-field"
            aria-label="Filter by epistemic tier"
            value={tierFilter}
            onChange={(e) => {
              setTierFilter(e.target.value);
              setPageIdx(1);
            }}
          >
            <option value="all">All Epistemic Tiers</option>
            {Object.entries(EPISTEMIC_TIER_META).map(([k, v]) => (
              <option key={k} value={k}>
                {v.label}
              </option>
            ))}
            <option value="scanned_only">Surveyed Metadata Only</option>
          </select>

          <select
            className="select-field"
            aria-label="Filter by study design"
            value={designFilter}
            onChange={(e) => {
              setDesignFilter(e.target.value);
              setPageIdx(1);
            }}
          >
            <option value="all">All Study Designs</option>
            {designCounts.map(([d, cnt]) => (
              <option key={d} value={d}>
                {formatStudyDesign(d)} ({cnt})
              </option>
            ))}
          </select>

          <select
            className="select-field"
            aria-label="Filter by publication era"
            value={eraFilter}
            onChange={(e) => {
              setEraFilter(e.target.value);
              setPageIdx(1);
            }}
          >
            <option value="all">All Eras</option>
            <option value="2020_plus">2020–Present</option>
            <option value="2010_2019">2010–2019</option>
            <option value="2000_2009">2000–2009</option>
            <option value="pre_2000">Pre-2000</option>
          </select>

          <select
            className="select-field"
            aria-label="Filter by institutional geography"
            value={geoFilter}
            onChange={(e) => {
              setGeoFilter(e.target.value);
              setPageIdx(1);
            }}
          >
            <option value="all">All Regions (WEIRD &amp; Global)</option>
            <option value="weird">WEIRD Institutions</option>
            <option value="non_weird">Non-WEIRD Institutions</option>
            <option value="unknown">Region Unknown</option>
          </select>

          <select
            className="select-field"
            aria-label="Filter by text and extraction depth"
            value={depthFilter}
            onChange={(e) => {
              setDepthFilter(e.target.value);
              setPageIdx(1);
            }}
          >
            <option value="all">All Depths</option>
            <option value="deep_extracted">Deep Extracted Core ({extractedTotal})</option>
            <option value="has_quotes">Has Verified Verbatim Quotes</option>
            <option value="full_text">Open-Access Full Text ({fullTextTotal})</option>
            <option value="abstract_only">Abstract Only</option>
          </select>

          {hasActiveFilters && (
            <button type="button" className="btn btn-sm" onClick={resetFilters}>
              <RotateCcw size={12} /> Reset
            </button>
          )}
        </div>

        {/* Status & Pagination Top Strip */}
        <div className="bib-status-row">
          <div style={{ fontSize: 12.5, color: 'var(--muted)' }}>
            Showing <strong style={{ color: 'var(--ink)' }}>{filtered.length}</strong> of{' '}
            <strong style={{ color: 'var(--ink)' }}>{papers.length}</strong> surveyed works
            {' · '}
            <span>{primaryTotal} primary focus</span>
            {' · '}
            <span>{extractedTotal} deeply extracted</span>
            {' · '}
            <span>{fullTextTotal} OA full-text</span>
            {' · '}
            <span>{metaTotal} meta-analyses / reviews</span>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, fontSize: 12 }}>
            <label style={{ display: 'inline-flex', alignItems: 'center', gap: 5, color: 'var(--muted)' }}>
              Per page:
              <select
                className="select-field"
                style={{ padding: '3px 7px', fontSize: 12 }}
                value={pageSize}
                onChange={(e) => {
                  setPageSize(Number(e.target.value));
                  setPageIdx(1);
                }}
              >
                <option value={25}>25</option>
                <option value={50}>50</option>
                <option value={100}>100</option>
                <option value={0}>All</option>
              </select>
            </label>
            {totalPages > 1 && (
              <div style={{ display: 'inline-flex', alignItems: 'center', gap: 4 }}>
                <button
                  type="button"
                  className="btn btn-sm"
                  disabled={safePage <= 1}
                  onClick={() => setPageIdx((p) => Math.max(1, p - 1))}
                  aria-label="Previous page"
                >
                  <ChevronLeft size={13} />
                </button>
                <span style={{ fontFamily: 'var(--mono)', fontSize: 11.5, padding: '0 4px' }}>
                  {safePage} / {totalPages}
                </span>
                <button
                  type="button"
                  className="btn btn-sm"
                  disabled={safePage >= totalPages}
                  onClick={() => setPageIdx((p) => Math.min(totalPages, p + 1))}
                  aria-label="Next page"
                >
                  <ChevronRight size={13} />
                </button>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Empty State */}
      {filtered.length === 0 ? (
        <div className="unresearched-hero" style={{ textAlign: 'center', padding: 32 }}>
          <p style={{ margin: '0 0 12px', color: 'var(--muted)' }}>
            No papers matched the current filter combination.
          </p>
          <button type="button" className="btn btn-sm" onClick={resetFilters}>
            <RotateCcw size={13} /> Clear All Filters
          </button>
        </div>
      ) : viewMode === 'table' ? (
        /* Compact Scannable Table View for 200-350+ Works */
        <div className="chart-panel" style={{ padding: 0, overflowX: 'auto' }}>
          <table className="data-table bib-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Work &amp; Authors</th>
                <th>Year</th>
                <th>Relevance</th>
                <th>Discipline</th>
                <th>Design</th>
                <th>Depth / Tier</th>
                <th style={{ textAlign: 'right' }}>Cites</th>
                <th>Links</th>
              </tr>
            </thead>
            <tbody>
              {pageSlice.map((paper) => {
                const ext = extMap.get(paper.id);
                const disc = getDisciplineMeta(paper.primary_discipline);
                const appMeta = APPROACH_META[getApproachForDiscipline(paper.primary_discipline)];
                const tier = ext ? EPISTEMIC_TIER_META[ext.epistemic_tier] : null;
                const design = getPaperCanonicalDesign(paper, ext);
                const isHighlighted = paper.id === highlightedPaperId;
                const links = resolvePaperLinks(paper);
                const relMeta = RELEVANCE_TIER_META[paper.relevance_tier || 'core_primary'] || RELEVANCE_TIER_META.core_primary;
                return (
                  <tr
                    key={paper.id}
                    id={`paper-${paper.id}`}
                    style={{
                      background: isHighlighted ? 'var(--accent-soft)' : undefined,
                      cursor: 'default',
                    }}
                  >
                    <td style={{ fontFamily: 'var(--mono)', fontSize: 11, whiteSpace: 'nowrap' }}>
                      {paper.id}
                    </td>
                    <td style={{ minWidth: 260, maxWidth: 420 }}>
                      <div style={{ fontWeight: 600, fontSize: 13, lineHeight: 1.35, color: 'var(--ink)' }}>
                        {paper.title}
                      </div>
                      <div style={{ fontSize: 11.5, color: 'var(--muted)', marginTop: 2 }}>
                        {paper.authors.slice(0, 3).join(', ')}
                        {paper.authors.length > 3 ? ' et al.' : ''}
                        {paper.venue ? ` · ${paper.venue}` : ''}
                      </div>
                    </td>
                    <td style={{ fontFamily: 'var(--mono)', fontSize: 12, whiteSpace: 'nowrap' }}>
                      {paper.year || '—'}
                    </td>
                    <td style={{ whiteSpace: 'nowrap' }}>
                      <span
                        className={`rel-pill ${relMeta.cls}`}
                        title={paper.relevance_reason || relMeta.label}
                      >
                        {relMeta.short}
                        {paper.relevance_score ? ` · ${Math.round(paper.relevance_score)}` : ''}
                      </span>
                    </td>
                    <td style={{ whiteSpace: 'nowrap', fontSize: 12 }}>
                      <span className="legend-dot" style={{ background: disc.color, marginRight: 5 }} />
                      {disc.short}
                      <span style={{ fontSize: 10.5, color: appMeta.color, marginLeft: 5 }}>
                        ({appMeta.short})
                      </span>
                    </td>
                    <td style={{ fontSize: 11.5, color: 'var(--ink-secondary)', whiteSpace: 'nowrap' }}>
                      {formatStudyDesign(design)}
                    </td>
                    <td style={{ whiteSpace: 'nowrap' }}>
                      {ext ? (
                        <span className="tag tag-researched" style={{ fontSize: 10.5 }}>
                          Extracted{tier ? ` · ${tier.label.split(' ')[0]}` : ''}
                        </span>
                      ) : (
                        <span className="tag" style={{ fontSize: 10.5 }}>
                          {paper.text_depth === 'full_text' ? 'Surveyed · OA FT' : 'Surveyed'}
                        </span>
                      )}
                    </td>
                    <td style={{ fontFamily: 'var(--mono)', fontSize: 12, textAlign: 'right', whiteSpace: 'nowrap' }}>
                      {formatCitationCount(paper, true)}
                    </td>
                    <td>
                      {links.length > 0 ? (
                        <div className="bib-links-group">
                          {links.map((lnk) => (
                            <a
                              key={lnk.href}
                              href={lnk.href}
                              target="_blank"
                              rel="noreferrer"
                              className={`bib-link-pill ${lnk.kind === 'oa' ? 'oa' : ''}`}
                            >
                              {lnk.label === 'PMC Full Text' ? 'PMC' : lnk.label} <ExternalLink size={10} />
                            </a>
                          ))}
                        </div>
                      ) : (
                        '—'
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      ) : (
        /* Detailed Cards View */
        <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
          {pageSlice.map((paper) => {
            const ext = extMap.get(paper.id);
            const disc = getDisciplineMeta(paper.primary_discipline);
            const appMeta = APPROACH_META[getApproachForDiscipline(paper.primary_discipline)];
            const tier = ext ? EPISTEMIC_TIER_META[ext.epistemic_tier] : null;
            const design = getPaperCanonicalDesign(paper, ext);
            const isHighlighted = paper.id === highlightedPaperId;
            const absExpanded = Boolean(expandedAbstracts[paper.id]);
            const links = resolvePaperLinks(paper);
            const relMeta = RELEVANCE_TIER_META[paper.relevance_tier || 'core_primary'] || RELEVANCE_TIER_META.core_primary;

            return (
              <article
                key={paper.id}
                id={`paper-${paper.id}`}
                style={{
                  background: 'var(--surface)',
                  border: isHighlighted ? '2px solid var(--accent)' : '1px solid var(--border)',
                  borderRadius: 'var(--radius-md)',
                  padding: '16px 20px',
                  boxShadow: 'var(--shadow-sm)',
                }}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 12, flexWrap: 'wrap' }}>
                  <div className="meta-row">
                    <span className="tag tag-mono">{paper.id}</span>
                    <span
                      className={`rel-pill ${relMeta.cls}`}
                      title={paper.relevance_reason || relMeta.label}
                    >
                      {relMeta.label}
                      {paper.relevance_score ? ` · ${Math.round(paper.relevance_score)}` : ''}
                    </span>
                    {ext ? (
                      <span className="tag tag-researched">Deep Extracted</span>
                    ) : (
                      <span className="tag">Corpus Surveyed</span>
                    )}
                    <span className="tag" style={{ color: appMeta.color, fontWeight: 600 }}>
                      {appMeta.short}
                    </span>
                    <span className="tag">
                      <span className="legend-dot" style={{ background: disc.color }} />
                      {disc.label}
                    </span>
                    {tier && (
                      <span className="tag" style={{ color: tier.color }}>
                        {tier.label}
                      </span>
                    )}
                    <span className="tag">
                      {paper.text_depth === 'full_text' ? 'OA Full Text' : 'Abstract'}
                    </span>
                    <span className="tag">{formatStudyDesign(design)}</span>
                    {paper.author_countries?.[0] && (
                      <span className="tag tag-mono">
                        {paper.author_countries[0]} · {geoBucket(paper) === 'weird' ? 'WEIRD' : 'Non-WEIRD'}
                      </span>
                    )}
                  </div>
                  <div style={{ fontSize: 12, color: 'var(--muted)', display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
                    <span>{paper.year || 'n.d.'}</span>
                    <span>·</span>
                    <span>{formatCitationCount(paper, false)}</span>
                    {links.length > 0 && (
                      <div className="bib-links-group">
                        {links.map((lnk) => (
                          <a
                            key={lnk.href}
                            href={lnk.href}
                            target="_blank"
                            rel="noreferrer"
                            className={`bib-link-pill ${lnk.kind === 'oa' ? 'oa' : ''}`}
                          >
                            {lnk.label} <ExternalLink size={11} />
                          </a>
                        ))}
                      </div>
                    )}
                  </div>
                </div>

                <h4 style={{ fontFamily: 'var(--serif)', fontSize: 18, margin: '8px 0 4px', lineHeight: 1.3 }}>
                  {paper.title}
                </h4>
                <div style={{ fontSize: 12.5, color: 'var(--muted)', marginBottom: 8 }}>
                  {paper.authors.slice(0, 4).join(', ')}
                  {paper.authors.length > 4 ? ' et al.' : ''}
                  {paper.venue ? ` — ${paper.venue}` : ''}
                  {paper.doi ? ` · DOI: ${paper.doi}` : ''}
                </div>

                {ext ? (
                  <div style={{ display: 'grid', gridTemplateColumns: '1fr auto', gap: 16, alignItems: 'start', marginTop: 8 }}>
                    <div>
                      {ext.key_findings.length > 0 && (
                        <ul style={{ margin: '0 0 8px 18px', padding: 0, fontSize: 13, color: 'var(--ink-secondary)' }}>
                          {ext.key_findings.slice(0, 3).map((f, i) => (
                            <li key={i} style={{ marginBottom: 4 }}>
                              <strong>{f.dimension.replace(/_/g, ' ')}:</strong> {f.claim}
                            </li>
                          ))}
                        </ul>
                      )}
                      {ext.verbatim_excerpts
                        .filter((q) => q.verified)
                        .map((q, qi) => (
                          <blockquote key={qi} className="quote-block">
                            “{q.quote}”
                            <div
                              style={{
                                fontFamily: 'var(--sans)',
                                fontStyle: 'normal',
                                fontSize: 11,
                                color: 'var(--status-researched)',
                                display: 'flex',
                                alignItems: 'center',
                                gap: 4,
                                marginTop: 5,
                              }}
                            >
                              <CheckCircle2 size={12} /> Verified verbatim substring in cached source text
                            </div>
                          </blockquote>
                        ))}
                    </div>
                    <div style={{ minWidth: 165, fontSize: 11.5 }}>
                      <div className="kv-label">Paper BPS Weighting</div>
                      <div className="meter-track" style={{ height: 8, margin: '5px 0' }}>
                        <div style={{ width: `${ext.bps_bio * 100}%`, background: 'var(--bio)' }} />
                        <div style={{ width: `${ext.bps_psycho * 100}%`, background: 'var(--psycho)' }} />
                        <div style={{ width: `${ext.bps_social * 100}%`, background: 'var(--social)' }} />
                      </div>
                      <div style={{ fontFamily: 'var(--mono)', fontSize: 10.5, color: 'var(--muted)' }}>
                        B {Math.round(ext.bps_bio * 100)}% · P {Math.round(ext.bps_psycho * 100)}% · S{' '}
                        {Math.round(ext.bps_social * 100)}%
                      </div>
                      {ext.sample_size && (
                        <div style={{ marginTop: 6, color: 'var(--muted)' }}>
                          Sample N = <strong style={{ color: 'var(--ink)' }}>{ext.sample_size.toLocaleString()}</strong>
                        </div>
                      )}
                    </div>
                  </div>
                ) : paper.abstract ? (
                  <div style={{ marginTop: 6 }}>
                    <p style={{ margin: 0, fontSize: 13, color: 'var(--ink-secondary)', lineHeight: 1.55 }}>
                      {absExpanded || paper.abstract.length <= 280
                        ? paper.abstract
                        : `${paper.abstract.slice(0, 280)}…`}
                    </p>
                    {paper.abstract.length > 280 && (
                      <button
                        type="button"
                        className="bib-abstract-toggle"
                        onClick={() =>
                          setExpandedAbstracts((prev) => ({ ...prev, [paper.id]: !prev[paper.id] }))
                        }
                      >
                        {absExpanded ? 'Collapse abstract' : 'Expand abstract'}
                      </button>
                    )}
                  </div>
                ) : null}
              </article>
            );
          })}
        </div>
      )}

      {/* Bottom Pagination */}
      {totalPages > 1 && (
        <div className="bib-pagination-bar">
          <button
            type="button"
            className="btn btn-sm"
            disabled={safePage <= 1}
            onClick={() => {
              setPageIdx((p) => Math.max(1, p - 1));
              window.scrollTo({ top: 0, behavior: 'smooth' });
            }}
          >
            <ChevronLeft size={14} /> Previous
          </button>
          <span style={{ fontSize: 12.5, color: 'var(--muted)' }}>
            Page <strong style={{ color: 'var(--ink)' }}>{safePage}</strong> of{' '}
            <strong style={{ color: 'var(--ink)' }}>{totalPages}</strong> ({filtered.length} works)
          </span>
          <button
            type="button"
            className="btn btn-sm"
            disabled={safePage >= totalPages}
            onClick={() => {
              setPageIdx((p) => Math.min(totalPages, p + 1));
              window.scrollTo({ top: 0, behavior: 'smooth' });
            }}
          >
            Next <ChevronRight size={14} />
          </button>
        </div>
      )}
    </div>
  );
}
