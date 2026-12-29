import React from 'react';
import { CitationDisplayContext } from './citationDisplayContext';

function shortAuthorLabel(authors?: string[]): string {
  if (!authors || authors.length === 0) return '';
  const first = authors[0].trim();
  if (!first) return '';
  let surname = first;
  if (first.includes(',')) {
    surname = first.split(',')[0].trim();
  } else {
    const parts = first.split(/\s+/);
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
 * bullet lists, blockquotes, GFM tables, and interactive clickable `[P-XXXXXXXXXX]` citations.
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
