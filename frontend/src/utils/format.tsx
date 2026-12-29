import React from 'react';
import type { DiagnosisStatus, EpistemicTier, PaperRecord, RelationshipType } from '../types';

export const CLUSTER_META: Record<string, { label: string; color: string }> = {
  mood: { label: 'Mood', color: '#3b6ea5' },
  anxiety: { label: 'Anxiety', color: '#4f8c7a' },
  trauma_stress: { label: 'Trauma & Stress', color: '#b55d47' },
  neurodevelopmental: { label: 'Neurodevelopmental', color: '#c08538' },
  psychotic: { label: 'Psychotic Spectrum', color: '#8a4f63' },
  obsessive_compulsive: { label: 'Obsessive-Compulsive', color: '#58789e' },
  personality: { label: 'Personality', color: '#9c6848' },
  substance_addictive: { label: 'Substance & Addictive', color: '#6b7e4e' },
  eating_feeding: { label: 'Eating & Feeding', color: '#b87664' },
  somatic_dissociative: { label: 'Somatic & Dissociative', color: '#5d848d' },
  sleep_wake: { label: 'Sleep-Wake', color: '#4d6580' },
  neurocognitive: { label: 'Neurocognitive', color: '#78736a' },
  impulse_disruptive: { label: 'Impulse & Disruptive', color: '#a8693e' },
  contested_emerging: { label: 'Contested / Emerging', color: '#c48a28' },
  historical: { label: 'Historical Construct', color: '#7e6f63' },
};

export const DISCIPLINE_META: Record<string, { label: string; short: string; color: string }> = {
  psychiatry: { label: 'Psychiatry & Medicine', short: 'Psychiatry', color: '#346399' },
  clinical_psychology: { label: 'Clinical Psychology', short: 'Clin. Psych', color: '#3f846b' },
  neuroscience_genetics: { label: 'Neuroscience & Genetics', short: 'Neuro/Gen', color: '#4a7a96' },
  sociology_anthropology: { label: 'Sociology & Anthropology', short: 'Soc/Anthro', color: '#b86246' },
  philosophy_of_psychiatry: { label: 'Philosophy of Psychiatry', short: 'Philosophy', color: '#8a6b43' },
  epidemiology_public_health: { label: 'Epidemiology & Public Health', short: 'Epidemiology', color: '#5d7c52' },
  lived_experience_critical: { label: 'Lived Experience & Critical', short: 'Lived/Crit', color: '#9e545d' },
};

export const STATUS_LABELS: Record<DiagnosisStatus, string> = {
  core_dsm_icd: 'DSM-5-TR / ICD-11 Core',
  contested_emerging: 'Contested / Emerging',
  historical: 'Historical Construct',
};

export const RELATIONSHIP_LABELS: Record<RelationshipType, string> = {
  COMORBID_WITH: 'Comorbid with',
  SYMPTOM_OVERLAP: 'Symptom overlap',
  SPECTRUM_OF: 'Spectrum / continuum',
  SUBTYPE_OF: 'Subtype / specifier',
  DIFFERENTIAL_BOUNDARY: 'Differential boundary',
  HISTORICAL_PREDECESSOR: 'Historical lineage',
};

export const EPISTEMIC_TIER_META: Record<EpistemicTier, { label: string; color: string }> = {
  mainstream_consensus: { label: 'Mainstream Consensus', color: '#3b7a5e' },
  active_debate: { label: 'Active Scientific Debate', color: '#35669c' },
  heterodox_minority: { label: 'Heterodox Minority', color: '#b87a28' },
  fringe_or_discredited: { label: 'Fringe / Speculative / Discredited', color: '#b04b43' },
  historical: { label: 'Historical Framing', color: '#7a6c60' },
};

export function formatStudyDesign(raw: string): string {
  return raw
    .replace(/_/g, ' ')
    .replace(/\brct\b/gi, 'RCT')
    .replace(/\bgwas\b/gi, 'GWAS')
    .replace(/\b\w/g, (c) => c.toUpperCase());
}

export function downloadTextFile(filename: string, content: string, mime = 'text/markdown;charset=utf-8'): void {
  const blob = new Blob([content], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

export function buildBibTeX(papers: PaperRecord[]): string {
  return papers
    .map((p) => {
      const key = p.id.replace(/[^a-zA-Z0-9]/g, '');
      const authors = p.authors.length ? p.authors.join(' and ') : 'Unknown';
      const fields = [
        `  title = {${p.title.replace(/[{}]/g, '')}}`,
        `  author = {${authors.replace(/[{}]/g, '')}}`,
        p.year ? `  year = {${p.year}}` : null,
        p.venue ? `  journal = {${p.venue.replace(/[{}]/g, '')}}` : null,
        p.doi ? `  doi = {${p.doi}}` : null,
        p.url ? `  url = {${p.url}}` : null,
        `  note = {Nosology Atlas ID: ${p.id}; Discipline: ${p.primary_discipline}}`,
      ].filter(Boolean);
      return `@article{${key},\n${fields.join(',\n')}\n}`;
    })
    .join('\n\n');
}

export interface ResolvedPaperLink {
  label: string;
  href: string;
  kind: 'oa' | 'pubmed' | 'doi' | 'source';
}

export function normalizeExternalUrl(raw: string): string {
  const s = (raw || '').trim();
  if (!s) return '';
  if (s.startsWith('http://dx.doi.org/')) return 'https://doi.org/' + s.slice('http://dx.doi.org/'.length);
  if (s.startsWith('https://dx.doi.org/')) return 'https://doi.org/' + s.slice('https://dx.doi.org/'.length);
  if (s.startsWith('http://doi.org/')) return 'https://doi.org/' + s.slice('http://doi.org/'.length);
  if (s.startsWith('http://europepmc.org/')) return 'https://europepmc.org/' + s.slice('http://europepmc.org/'.length);
  if (s.startsWith('http://pubmed.ncbi.nlm.nih.gov/')) {
    return 'https://pubmed.ncbi.nlm.nih.gov/' + s.slice('http://pubmed.ncbi.nlm.nih.gov/'.length);
  }
  if (s.startsWith('http://pmc.ncbi.nlm.nih.gov/') || s.startsWith('http://www.ncbi.nlm.nih.gov/pmc/')) {
    return s.replace(/^http:\/\//, 'https://');
  }
  if (s.startsWith('http://plato.stanford.edu/')) return 'https://plato.stanford.edu/' + s.slice('http://plato.stanford.edu/'.length);
  return s;
}

export function resolvePaperLinks(paper: {
  doi?: string;
  pmid?: string;
  pmcid?: string;
  url?: string;
  open_access_url?: string;
}): ResolvedPaperLink[] {
  const links: ResolvedPaperLink[] = [];
  const seen = new Set<string>();
  const pushLink = (label: string, href: string, kind: ResolvedPaperLink['kind']) => {
    const clean = normalizeExternalUrl(href);
    if (!clean || (!clean.startsWith('https://') && !clean.startsWith('http://'))) return;
    if (seen.has(clean)) return;
    seen.add(clean);
    links.push({ label, href: clean, kind });
  };

  const pmcid = (paper.pmcid || '').trim();
  const pmid = (paper.pmid || '').trim();
  const doiRaw = (paper.doi || '').trim().replace(/^https?:\/\/(dx\.)?doi\.org\//i, '');

  if (pmcid) {
    const normPmc = pmcid.toUpperCase().startsWith('PMC') ? pmcid.toUpperCase() : `PMC${pmcid}`;
    pushLink('PMC Full Text', `https://pmc.ncbi.nlm.nih.gov/articles/${normPmc}/`, 'oa');
  } else if (paper.open_access_url) {
    pushLink('Open Access', paper.open_access_url, 'oa');
  }

  if (pmid) {
    pushLink('PubMed', `https://pubmed.ncbi.nlm.nih.gov/${pmid}/`, 'pubmed');
  }

  if (doiRaw) {
    pushLink('DOI', `https://doi.org/${doiRaw}`, 'doi');
  }

  if (links.length === 0 && paper.url) {
    const norm = normalizeExternalUrl(paper.url);
    let label = 'Source';
    if (norm.includes('plato.stanford.edu')) label = 'SEP Entry';
    else if (norm.includes('pubmed.ncbi.nlm.nih.gov')) label = 'PubMed';
    else if (norm.includes('europepmc.org')) label = 'Europe PMC';
    else if (norm.includes('doi.org/')) label = 'DOI';
    pushLink(label, norm, 'source');
  }

  return links;
}

export interface CitationDisplayContextValue {
  mode: 'superscript' | 'id';
  citationsIndex: Record<string, { title?: string; authors?: string[]; year?: number | null; venue?: string }>;
  numberMap: Map<string, number>;
}

export const CitationDisplayContext = React.createContext<CitationDisplayContextValue>({
  mode: 'id',
  citationsIndex: {},
  numberMap: new Map(),
});

function shortAuthorLabel(authors?: string[]): string {
  if (!authors || authors.length === 0) return '';
  const first = authors[0].trim();
  if (!first) return '';
  // Handle "Last, First" or "First Last" or "Last AB"
  let surname = first;
  if (first.includes(',')) {
    surname = first.split(',')[0].trim();
  } else {
    const parts = first.split(/\s+/);
    // PubMed often formats "Kendler KS" (last token is 1-3 uppercase initials)
    if (parts.length >= 2 && /^[A-Z]{1,3}$/.test(parts[parts.length - 1])) {
      surname = parts.slice(0, -1).join(' ');
    } else {
      surname = parts[parts.length - 1];
    }
  }
  return authors.length > 1 ? `${surname} et al.` : surname;
}

export function CiteChip({
  paperId,
  onCiteClick,
}: {
  paperId: string;
  onCiteClick?: (paperId: string) => void;
}) {
  const citeCtx = React.useContext(CitationDisplayContext);
  const info = citeCtx.citationsIndex[paperId];
  const num = citeCtx.numberMap.get(paperId);
  const author = shortAuthorLabel(info?.authors);
  const tip = info
    ? `${author ? `${author} ` : ''}${info.year ? `(${info.year}) ` : ''}— ${info.title || paperId} [${paperId}]`
    : `Inspect verified source ${paperId}`;

  if (citeCtx.mode === 'superscript') {
    const compact = author
      ? `${num != null ? `[${num}] ` : ''}${author}${info?.year ? ` (${info.year})` : ''}`
      : num != null
        ? `[${num}]`
        : paperId;
    return (
      <button
        type="button"
        className="cite-btn cite-chip-readable"
        title={tip}
        onClick={() => onCiteClick?.(paperId)}
      >
        {compact}
      </button>
    );
  }

  return (
    <button
      type="button"
      className="cite-btn"
      title={tip}
      onClick={() => onCiteClick?.(paperId)}
    >
      {paperId}
    </button>
  );
}

/**
 * Lightweight, safe Markdown-to-React renderer supporting paragraphs, headings, bold/italic/code,
 * bullet lists, blockquotes, GFM tables, and interactive clickable `[P-XXXXXXXXXX]` citations
 * (rendered either as clean academic superscripts `¹` `²` or raw `[P-...]` tags via CitationDisplayContext).
 */
export function RichMarkdown({
  text,
  onCiteClick,
}: {
  text: string;
  onCiteClick?: (paperId: string) => void;
}) {
  const citeCtx = React.useContext(CitationDisplayContext);
  if (!text) return null;

  const renderInline = (line: string, keyPrefix: string): React.ReactNode[] => {
    const tokenRegex = /(\[P-[A-Z0-9]{6,16}(?:\s*[;,]\s*P-[A-Z0-9]{6,16})*\]|\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)/g;
    const parts = line.split(tokenRegex);
    return parts.map((part, idx) => {
      const k = `${keyPrefix}-${idx}`;
      if (/^\[P-[A-Z0-9]{6,16}(?:\s*[;,]\s*P-[A-Z0-9]{6,16})*\]$/.test(part)) {
        const pids = part
          .slice(1, -1)
          .split(/\s*[;,]\s*/)
          .filter(Boolean);
        if (citeCtx.mode === 'superscript') {
          return (
            <span key={k} className="cite-sup-group">
              {pids.map((pid, pi) => {
                const num = citeCtx.numberMap.get(pid);
                const info = citeCtx.citationsIndex[pid];
                const author = info?.authors?.[0] ? `${info.authors[0]}${info.authors.length > 1 ? ' et al.' : ''}` : '';
                const tip = info
                  ? `${author ? `${author} ` : ''}${info.year ? `(${info.year}) ` : ''}— ${info.title || pid} [${pid}]`
                  : `Inspect verified source ${pid}`;
                return (
                  <button
                    key={`${k}-c-${pi}`}
                    type="button"
                    className="cite-sup-btn"
                    title={tip}
                    onClick={() => onCiteClick?.(pid)}
                  >
                    <sup>{num ?? pid.slice(2, 5)}</sup>
                  </button>
                );
              })}
            </span>
          );
        }
        return (
          <React.Fragment key={k}>
            {pids.map((pid, pi) => {
              const info = citeCtx.citationsIndex[pid];
              const tip = info?.title ? `${info.title} (${info.year || 'n.d.'})` : `Inspect verified source ${pid}`;
              return (
                <button
                  key={`${k}-c-${pi}`}
                  type="button"
                  className="cite-btn"
                  title={tip}
                  onClick={() => onCiteClick?.(pid)}
                >
                  {pid}
                </button>
              );
            })}
          </React.Fragment>
        );
      }
      if (part.startsWith('**') && part.endsWith('**')) {
        return <strong key={k}>{part.slice(2, -2)}</strong>;
      }
      if (part.startsWith('*') && part.endsWith('*')) {
        return <em key={k}>{part.slice(1, -1)}</em>;
      }
      if (part.startsWith('`') && part.endsWith('`')) {
        return <code key={k}>{part.slice(1, -1)}</code>;
      }
      return <React.Fragment key={k}>{part}</React.Fragment>;
    });
  };

  const blocks = text.split(/\n{2,}/).filter((b) => b.trim().length > 0);
  return (
    <div className="prose">
      {blocks.map((block, bIdx) => {
        const trimmed = block.trim();
        if (trimmed === '---' || trimmed === '***') {
          return <hr key={bIdx} className="prose-hr" />;
        }
        if (trimmed.startsWith('### ')) {
          return <h4 key={bIdx}>{renderInline(trimmed.slice(4), `h4-${bIdx}`)}</h4>;
        }
        if (trimmed.startsWith('## ')) {
          return <h3 key={bIdx}>{renderInline(trimmed.slice(3), `h3-${bIdx}`)}</h3>;
        }
        if (trimmed.startsWith('# ')) {
          return <h3 key={bIdx}>{renderInline(trimmed.slice(2), `h2-${bIdx}`)}</h3>;
        }
        const lines = trimmed.split('\n');
        // Blockquotes
        if (lines.every((l) => /^\s*>\s?/.test(l))) {
          return (
            <blockquote key={bIdx} className="quote-block">
              {renderInline(
                lines.map((l) => l.replace(/^\s*>\s?/, '')).join(' '),
                `bq-${bIdx}`
              )}
            </blockquote>
          );
        }
        // GFM table
        if (
          lines.length >= 2 &&
          lines[0].trim().startsWith('|') &&
          /^\|?[\s:-]+\|/.test(lines[1].trim())
        ) {
          const splitRow = (r: string) =>
            r
              .trim()
              .replace(/^\|/, '')
              .replace(/\|$/, '')
              .split('|')
              .map((c) => c.trim());
          const headers = splitRow(lines[0]);
          const bodyRows = lines.slice(2).map(splitRow);
          return (
            <div key={bIdx} style={{ overflowX: 'auto', margin: '12px 0' }}>
              <table className="data-table">
                <thead>
                  <tr>
                    {headers.map((h, hi) => (
                      <th key={hi}>{renderInline(h, `th-${bIdx}-${hi}`)}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {bodyRows.map((row, ri) => (
                    <tr key={ri} style={{ cursor: 'default' }}>
                      {row.map((cell, ci) => (
                        <td key={ci}>{renderInline(cell, `td-${bIdx}-${ri}-${ci}`)}</td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          );
        }
        // Unordered list
        if (lines.every((l) => /^\s*[-*•]\s+/.test(l))) {
          return (
            <ul key={bIdx}>
              {lines.map((l, li) => (
                <li key={li}>
                  {renderInline(l.replace(/^\s*[-*•]\s+/, ''), `li-${bIdx}-${li}`)}
                </li>
              ))}
            </ul>
          );
        }
        return <p key={bIdx}>{renderInline(lines.join(' '), `p-${bIdx}`)}</p>;
      })}
    </div>
  );
}
