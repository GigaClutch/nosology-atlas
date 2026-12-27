import { useMemo, useState } from 'react';
import { ExternalLink, Search, CheckCircle2 } from 'lucide-react';
import type { PaperExtraction, PaperRecord } from '../types';
import { DISCIPLINE_META, EPISTEMIC_TIER_META, formatStudyDesign } from '../utils/format';

interface PaperCatalogProps {
  papers: PaperRecord[];
  extractions: PaperExtraction[];
  highlightedPaperId?: string | null;
}

export function PaperCatalog({ papers, extractions, highlightedPaperId }: PaperCatalogProps) {
  const [query, setQuery] = useState('');
  const [discFilter, setDiscFilter] = useState('all');
  const [tierFilter, setTierFilter] = useState('all');
  const [depthFilter, setDepthFilter] = useState('all');

  const extMap = useMemo(() => new Map(extractions.map((e) => [e.paper_id, e])), [extractions]);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return papers
      .filter((p) => {
        const ext = extMap.get(p.id);
        if (discFilter !== 'all' && p.primary_discipline !== discFilter) return false;
        if (tierFilter !== 'all' && ext?.epistemic_tier !== tierFilter) return false;
        if (depthFilter !== 'all' && p.text_depth !== depthFilter) return false;
        if (q) {
          const hay = `${p.id} ${p.title} ${p.venue} ${p.authors.join(' ')} ${p.abstract}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      })
      .sort((a, b) => {
        if (a.id === highlightedPaperId) return -1;
        if (b.id === highlightedPaperId) return 1;
        return b.citation_count - a.citation_count;
      });
  }, [papers, extMap, query, discFilter, tierFilter, depthFilter, highlightedPaperId]);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
      <div
        style={{
          display: 'flex',
          flexWrap: 'wrap',
          gap: 10,
          alignItems: 'center',
          padding: 14,
          background: 'var(--surface)',
          border: '1px solid var(--border)',
          borderRadius: 'var(--radius-md)',
        }}
      >
        <div className="search-box">
          <Search size={15} className="search-icon" />
          <input
            className="input-field"
            placeholder="Filter papers by ID, title, author, topic…"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />
        </div>
        <select className="select-field" value={discFilter} onChange={(e) => setDiscFilter(e.target.value)}>
          <option value="all">All Disciplines ({papers.length})</option>
          {Object.entries(DISCIPLINE_META).map(([k, v]) => (
            <option key={k} value={k}>
              {v.label}
            </option>
          ))}
        </select>
        <select className="select-field" value={tierFilter} onChange={(e) => setTierFilter(e.target.value)}>
          <option value="all">All Epistemic Tiers</option>
          {Object.entries(EPISTEMIC_TIER_META).map(([k, v]) => (
            <option key={k} value={k}>
              {v.label}
            </option>
          ))}
        </select>
        <select className="select-field" value={depthFilter} onChange={(e) => setDepthFilter(e.target.value)}>
          <option value="all">Full Text &amp; Abstracts</option>
          <option value="full_text">Open-Access Full Text Only</option>
          <option value="abstract_only">Abstract Only</option>
        </select>
        <span style={{ marginLeft: 'auto', fontSize: 12, color: 'var(--muted)' }}>
          Showing <strong style={{ color: 'var(--ink)' }}>{filtered.length}</strong> of {papers.length} verified works
        </span>
      </div>

      <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
        {filtered.map((paper) => {
          const ext = extMap.get(paper.id);
          const disc = DISCIPLINE_META[paper.primary_discipline];
          const tier = ext ? EPISTEMIC_TIER_META[ext.epistemic_tier] : null;
          const isHighlighted = paper.id === highlightedPaperId;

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
                  {disc && (
                    <span className="tag">
                      <span className="legend-dot" style={{ background: disc.color }} />
                      {disc.label}
                    </span>
                  )}
                  {tier && (
                    <span className="tag" style={{ color: tier.color }}>
                      {tier.label}
                    </span>
                  )}
                  <span className="tag">
                    {paper.text_depth === 'full_text' ? 'OA Full Text' : 'Abstract'}
                  </span>
                  {ext && <span className="tag">{formatStudyDesign(ext.study_design)}</span>}
                </div>
                <div style={{ fontSize: 12, color: 'var(--muted)', display: 'flex', alignItems: 'center', gap: 10 }}>
                  <span>{paper.year || 'n.d.'}</span>
                  <span>·</span>
                  <span>{paper.citation_count.toLocaleString()} citations</span>
                  {paper.url && (
                    <a
                      href={paper.url}
                      target="_blank"
                      rel="noreferrer"
                      style={{ display: 'inline-flex', alignItems: 'center', gap: 4, fontWeight: 600 }}
                    >
                      Source <ExternalLink size={12} />
                    </a>
                  )}
                </div>
              </div>

              <h4 style={{ fontFamily: 'var(--serif)', fontSize: 18, margin: '8px 0 4px', lineHeight: 1.3 }}>
                {paper.title}
              </h4>
              <div style={{ fontSize: 12.5, color: 'var(--muted)', marginBottom: 10 }}>
                {paper.authors.slice(0, 4).join(', ')}
                {paper.authors.length > 4 ? ' et al.' : ''}
                {paper.venue ? ` — ${paper.venue}` : ''}
                {paper.doi ? ` · DOI: ${paper.doi}` : ''}
              </div>

              {ext && (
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
              )}
            </article>
          );
        })}
      </div>
    </div>
  );
}
