import { useState } from 'react';
import {
  AlertTriangle,
  BarChart3,
  BookMarked,
  Check,
  CheckCircle2,
  Code2,
  Copy,
  Download,
  FileCode2,
  FileText,
  GraduationCap,
  Layers,
  Microscope,
  Printer,
  RefreshCw,
  ShieldCheck,
} from 'lucide-react';
import type { DocStatus, DocType, DossierManifest, PaperRecord } from '../../types';
import { buildBibTeX, downloadTextFile } from '../../utils/format';

export type RefreshTarget = 'all_stale' | 'analysis' | 'main' | 'novice' | 'intermediate' | 'expert' | 'audit';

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
  refreshing?: boolean;
  onRefreshPage?: (target: RefreshTarget) => void;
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

function statusTooltip(status: DocStatus | undefined, staleReason?: string): string {
  if (status === 'ready') return 'Up to date with current bibliography';
  if (status === 'stale') return `Outdated — ${staleReason || 'bibliography updated since generation'}`;
  if (status === 'preliminary') return 'Preliminary corpus data indexed';
  if (status === 'generating') return 'Currently generating…';
  if (status === 'failed') return 'Last generation failed';
  return 'Not generated yet';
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
  refreshing = false,
  onRefreshPage,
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

  const activeEntry = manifest.documents?.[activePage];
  const bibEntry = manifest.documents?.bibliography;
  const stalePages = (['analysis', 'main', 'novice', 'intermediate', 'expert', 'audit'] as DocType[]).filter(
    (dt) => manifest.documents?.[dt]?.status === 'stale'
  );
  const isPageStale = activeEntry?.status === 'stale';
  const isPageReady = activeEntry?.status === 'ready' || activeEntry?.status === 'preliminary';
  const canRefreshCurrent = activePage !== 'bibliography' && (isPageStale || isPageReady);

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
                <span className={statusDotClass(st)} title={statusTooltip(st, entry?.stale_reason)} />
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

      {/* Per-Page Bibliography Freshness Signal + Refresh Controls */}
      {manifest.paper_count > 0 && (
        <div
          id="page-freshness-bar"
          className={`freshness-bar ${
            isPageStale || (activePage === 'bibliography' && stalePages.length > 0) ? 'stale' : 'fresh'
          }`}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
            {activePage === 'bibliography' ? (
              stalePages.length > 0 ? (
                <>
                  <span className="freshness-badge stale">
                    <AlertTriangle size={12} /> {stalePages.length} Page{stalePages.length > 1 ? 's' : ''} Outdated
                  </span>
                  <span className="freshness-text">
                    Bibliography now has <strong>{manifest.paper_count}</strong> works —{' '}
                    {stalePages.join(', ')} need refreshing to reflect the updated sources.
                  </span>
                </>
              ) : (
                <>
                  <span className="freshness-badge fresh">
                    <CheckCircle2 size={12} /> Canonical Source Up to Date
                  </span>
                  <span className="freshness-text">
                    All generated pages are synced with this {manifest.paper_count}-work bibliography.
                  </span>
                </>
              )
            ) : isPageStale ? (
              <>
                <span className="freshness-badge stale">
                  <AlertTriangle size={12} /> Outdated
                </span>
                <span className="freshness-text">
                  {activeEntry?.stale_reason ||
                    `Bibliography updated since this page was generated (built on ${activeEntry?.source_bib_paper_count ?? '?'} works; bibliography now has ${manifest.paper_count}).`}
                </span>
              </>
            ) : isPageReady ? (
              <>
                <span className="freshness-badge fresh">
                  <CheckCircle2 size={12} /> Up to date
                </span>
                <span className="freshness-text">
                  Synced with current bibliography ({manifest.paper_count} works
                  {bibEntry?.generated_at ? ` · updated ${bibEntry.generated_at.slice(0, 10)}` : ''}).
                </span>
              </>
            ) : (
              <span className="freshness-text">
                Not generated yet · Bibliography ready with {manifest.paper_count} works.
              </span>
            )}
          </div>

          {onRefreshPage && (
            <div style={{ display: 'flex', alignItems: 'center', gap: 6, flexWrap: 'wrap' }}>
              {canRefreshCurrent && (
                <button
                  type="button"
                  id="btn-refresh-page"
                  className={`btn btn-sm ${isPageStale ? 'btn-primary' : ''}`}
                  disabled={refreshing}
                  onClick={() => onRefreshPage(activePage as RefreshTarget)}
                  title={`Refresh ${activePage} page from the current bibliography`}
                >
                  <RefreshCw size={12} className={refreshing ? 'spin-icon' : ''} />
                  {isPageStale ? 'Refresh Page' : 'Refresh'}
                </button>
              )}
              {stalePages.length > 0 && (activePage === 'bibliography' || stalePages.length > 1) && (
                <button
                  type="button"
                  id="btn-refresh-all-stale"
                  className="btn btn-sm btn-primary"
                  disabled={refreshing}
                  onClick={() => onRefreshPage('all_stale')}
                  title={`Refresh all ${stalePages.length} outdated pages from the current bibliography`}
                >
                  <RefreshCw size={12} className={refreshing ? 'spin-icon' : ''} />
                  Refresh All Outdated ({stalePages.length})
                </button>
              )}
            </div>
          )}
        </div>
      )}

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
