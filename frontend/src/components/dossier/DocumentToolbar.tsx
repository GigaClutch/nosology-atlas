import { useState } from 'react';
import {
  BarChart3,
  BookMarked,
  Check,
  Code2,
  Copy,
  Download,
  FileCode2,
  FileText,
  GraduationCap,
  Layers,
  Microscope,
  Printer,
  ShieldCheck,
} from 'lucide-react';
import type { DocStatus, DocType, DossierManifest, PaperRecord } from '../../types';
import { buildBibTeX, downloadTextFile } from '../../utils/format';

interface DocumentToolbarProps {
  diagnosisId: string;
  activePage: DocType;
  manifest: DossierManifest;
  rawMd?: string;
  papers?: PaperRecord[];
  showRawMd: boolean;
  onToggleRawMd: () => void;
  citeMode?: 'superscript' | 'id';
  onToggleCiteMode?: () => void;
  onNavigatePage: (page: DocType) => void;
}

const DOC_TABS: { key: DocType; label: string; shortLabel: string; icon: typeof FileText; group: 'core' | 'tier' | 'qa' }[] = [
  { key: 'main', label: 'Main Hub', shortLabel: 'Main Hub', icon: Layers, group: 'core' },
  { key: 'bibliography', label: 'Bibliography', shortLabel: 'Sources', icon: BookMarked, group: 'core' },
  { key: 'analysis', label: 'Data Analysis', shortLabel: 'Analysis', icon: BarChart3, group: 'core' },
  { key: 'novice', label: 'Novice', shortLabel: 'Novice', icon: FileText, group: 'tier' },
  { key: 'intermediate', label: 'Intermediate', shortLabel: 'Intermediate', icon: GraduationCap, group: 'tier' },
  { key: 'expert', label: 'Expert', shortLabel: 'Expert', icon: Microscope, group: 'tier' },
  { key: 'audit', label: 'Audit', shortLabel: 'Audit', icon: ShieldCheck, group: 'qa' },
];

export function docPageHref(diagnosisId: string, page: DocType): string {
  const slug = encodeURIComponent(diagnosisId);
  return page === 'main' ? `#/diagnosis/${slug}` : `#/diagnosis/${slug}/${page}`;
}

export function statusDotClass(status: DocStatus | undefined): string {
  if (status === 'ready') return 'doc-dot ready';
  if (status === 'preliminary') return 'doc-dot preliminary';
  if (status === 'generating') return 'doc-dot generating';
  if (status === 'stale') return 'doc-dot stale';
  if (status === 'failed') return 'doc-dot failed';
  return 'doc-dot empty';
}

export function DocumentToolbar({
  diagnosisId,
  activePage,
  manifest,
  rawMd = '',
  papers = [],
  showRawMd,
  onToggleRawMd,
  citeMode = 'superscript',
  onToggleCiteMode,
  onNavigatePage,
}: DocumentToolbarProps) {
  const [copied, setCopied] = useState(false);

  const handleCopyLink = () => {
    navigator.clipboard?.writeText(window.location.href).catch(() => {});
    setCopied(true);
    setTimeout(() => setCopied(false), 1800);
  };

  const handleDownloadMd = () => {
    if (!rawMd) return;
    downloadTextFile(`${diagnosisId}_${activePage}.md`, rawMd);
  };

  const handleDownloadBib = () => {
    if (!papers.length) return;
    downloadTextFile(`${diagnosisId}_bibliography.bib`, buildBibTeX(papers), 'application/x-bibtex;charset=utf-8');
  };

  const canShowMarkdown = Boolean(rawMd && rawMd.trim().length > 0);
  const isProsePage = activePage === 'main' || activePage === 'novice' || activePage === 'intermediate' || activePage === 'expert';

  return (
    <div className="doc-toolbar-wrap no-print">
      <nav className="doc-nav-bar" aria-label="Diagnosis documents">
        {DOC_TABS.map((tab, idx) => {
          const entry = manifest.documents?.[tab.key];
          const st = entry?.status as DocStatus | undefined;
          const Icon = tab.icon;
          const isActive = activePage === tab.key;
          const showDivider = idx === 3 || idx === 6;

          return (
            <span key={tab.key} style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
              {showDivider && <span className="doc-nav-divider" aria-hidden="true" />}
              <a
                href={docPageHref(diagnosisId, tab.key)}
                className={`doc-tab ${isActive ? 'active' : ''} ${tab.group === 'tier' ? 'doc-tab-tier' : ''}`}
                onClick={(e) => {
                  if (!e.metaKey && !e.ctrlKey && !e.shiftKey) {
                    e.preventDefault();
                    onNavigatePage(tab.key);
                  }
                }}
              >
                <span className={statusDotClass(st)} title={`Status: ${st || 'not_generated'}`} />
                <Icon size={14} />
                <span>{tab.label}</span>
                {tab.key === 'bibliography' && manifest.paper_count > 0 && (
                  <span className="doc-tab-count">{manifest.paper_count}</span>
                )}
              </a>
            </span>
          );
        })}
      </nav>

      <div className="doc-utility-bar">
        <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
          {manifest.documents?.[activePage]?.word_count ? (
            <span className="doc-meta-chip">
              {manifest.documents[activePage].word_count.toLocaleString()} words
            </span>
          ) : null}
          {manifest.documents?.[activePage]?.file && (
            <span className="doc-meta-chip" style={{ fontFamily: 'var(--mono)' }}>
              data/dossiers/{diagnosisId}/{manifest.documents[activePage].file}
            </span>
          )}
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: 6, flexWrap: 'wrap' }}>
          {isProsePage && onToggleCiteMode && (
            <button
              type="button"
              id="btn-toggle-cite-mode"
              className="btn btn-sm"
              onClick={onToggleCiteMode}
              title="Switch between reader-friendly superscript citation numbers and raw [P-...] source IDs"
            >
              {citeMode === 'superscript' ? 'Cites: ¹ ²' : 'Cites: [P-ID]'}
            </button>
          )}
          {canShowMarkdown && (
            <button
              type="button"
              id="btn-toggle-raw-md"
              className={`btn btn-sm ${showRawMd ? 'btn-primary' : ''}`}
              onClick={onToggleRawMd}
              title="Toggle between rendered view and raw Markdown source"
            >
              <Code2 size={13} />
              {showRawMd ? 'Rendered View' : 'Raw .md'}
            </button>
          )}
          {canShowMarkdown && (
            <button
              type="button"
              className="btn btn-sm"
              onClick={handleDownloadMd}
              title={`Download ${activePage}.md`}
            >
              <Download size={13} />
              .md
            </button>
          )}
          {activePage === 'bibliography' && papers.length > 0 && (
            <button
              type="button"
              className="btn btn-sm"
              onClick={handleDownloadBib}
              title="Export all cataloged works as BibTeX"
            >
              <FileCode2 size={13} />
              BibTeX
            </button>
          )}
          <button type="button" className="btn btn-sm" onClick={handleCopyLink} title="Copy permalink">
            {copied ? <Check size={13} /> : <Copy size={13} />}
            {copied ? 'Copied' : 'Link'}
          </button>
          <button
            type="button"
            className="btn btn-sm"
            onClick={() => window.print()}
            title="Print or save page as PDF"
          >
            <Printer size={13} />
            Print
          </button>
        </div>
      </div>
    </div>
  );
}
