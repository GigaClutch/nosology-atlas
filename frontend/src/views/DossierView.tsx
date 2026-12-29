import { useCallback, useEffect, useMemo, useState } from 'react';
import { ArrowLeft, Check, Copy, ExternalLink, RefreshCw, Sparkles, X } from 'lucide-react';
import { fetchDiagnosisPage, isStaticMode, refreshDiagnosisPages } from '../api';
import { ScopedAuditPanel } from '../components/AuditPanel';
import { AnalysisCharts } from '../components/Charts/AnalysisCharts';
import { DocumentToolbar, type RefreshTarget } from '../components/dossier/DocumentToolbar';
import { MainHubPage } from '../components/dossier/MainHubPage';
import { TierExplanationPage } from '../components/dossier/TierExplanationPage';
import { LiveRunMonitor } from '../components/LiveRunMonitor';
import { PaperCatalog } from '../components/PaperCatalog';
import type {
  AnyPagePayload,
  CitationIndexEntry,
  DiagnosisNode,
  DocType,
  HealthPayload,
  ReaderLevel,
  ResearchRun,
} from '../types';
import {
  APPROACH_META,
  CLUSTER_META,
  EPISTEMIC_TIER_META,
  STATUS_LABELS,
  getApproachForDiscipline,
  getDisciplineMeta,
  resolvePaperLinks,
} from '../utils/format';
import { CitationDisplayContext } from '../utils/citationDisplayContext';

interface DossierViewProps {
  diagnosisId: string;
  page: DocType;
  citePaperId?: string | null;
  allDiagnoses: DiagnosisNode[];
  health: HealthPayload | null;
  activeRun: ResearchRun | null;
  onBack: () => void;
  onNavigatePage: (page: DocType, cite?: string | null) => void;
  onOpenDiagnosis: (id: string) => void;
  onRequestResearch: (node: DiagnosisNode, hasExistingRun: boolean) => void;
  onGenerateTier: (diagnosisId: string, tier: ReaderLevel) => Promise<void>;
  onRunStarted?: (run: ResearchRun) => void;
  onRunFinished: () => void;
  onOpenBackendModal: () => void;
}

export function DossierView({
  diagnosisId,
  page,
  citePaperId,
  allDiagnoses,
  health,
  activeRun,
  onBack,
  onNavigatePage,
  onOpenDiagnosis,
  onRequestResearch,
  onGenerateTier,
  onRunStarted,
  onRunFinished,
  onOpenBackendModal,
}: DossierViewProps) {
  const [payload, setPayload] = useState<AnyPagePayload | null>(null);
  const [loadedKey, setLoadedKey] = useState('');
  const [refetching, setRefetching] = useState(false);
  const [error, setError] = useState('');
  const [showRawMd, setShowRawMd] = useState(false);
  const [inspectedCite, setInspectedCite] = useState<CitationIndexEntry | null>(null);
  const [refreshing, setRefreshing] = useState(false);
  const [refreshModalTarget, setRefreshModalTarget] = useState<RefreshTarget | null>(null);
  const [refreshPromptCopied, setRefreshPromptCopied] = useState(false);
  const [refreshNotice, setRefreshNotice] = useState('');
  const [citeMode, setCiteMode] = useState<'superscript' | 'id'>(() => {
    try {
      const saved = window.localStorage.getItem('nosology_cite_mode');
      return saved === 'id' ? 'id' : 'superscript';
    } catch {
      return 'superscript';
    }
  });

  const currentKey = `${diagnosisId}:${page}`;
  const loading = refetching || loadedKey !== currentKey;

  const handleToggleCiteMode = useCallback(() => {
    setCiteMode((prev) => {
      const next = prev === 'superscript' ? 'id' : 'superscript';
      try {
        window.localStorage.setItem('nosology_cite_mode', next);
      } catch {
        // ignore storage errors
      }
      return next;
    });
  }, []);

  const diagnosisLookup = useMemo(() => new Map(allDiagnoses.map((d) => [d.id, d])), [allDiagnoses]);

  const reloadPage = useCallback(async () => {
    setRefetching(true);
    setError('');
    try {
      const data = await fetchDiagnosisPage(diagnosisId, page);
      setPayload(data);
      setLoadedKey(`${diagnosisId}:${page}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load diagnosis document.');
    } finally {
      setRefetching(false);
    }
  }, [diagnosisId, page]);

  useEffect(() => {
    let active = true;
    fetchDiagnosisPage(diagnosisId, page)
      .then((data) => {
        if (!active) return;
        setPayload(data);
        setLoadedKey(`${diagnosisId}:${page}`);
        setError('');
        setShowRawMd(false);
        setInspectedCite(null);
        setRefreshNotice('');
      })
      .catch((err) => {
        if (!active) return;
        setError(err instanceof Error ? err.message : 'Failed to load diagnosis document.');
        setLoadedKey(`${diagnosisId}:${page}`);
      });
    return () => {
      active = false;
    };
  }, [diagnosisId, page]);

  const handleCiteClick = useCallback(
    (paperId: string) => {
      if (payload && 'citations_index' in payload && payload.citations_index?.[paperId]) {
        setInspectedCite(payload.citations_index[paperId]);
        return;
      }
      onNavigatePage('bibliography', paperId);
    },
    [payload, onNavigatePage]
  );

  const handleRunDone = useCallback(() => {
    reloadPage();
    onRunFinished();
  }, [reloadPage, onRunFinished]);

  const handleGenerateTier = useCallback(
    async (tier: ReaderLevel) => {
      await onGenerateTier(diagnosisId, tier);
    },
    [diagnosisId, onGenerateTier]
  );

  const handleRefreshPage = useCallback(
    async (target: RefreshTarget) => {
      setRefreshNotice('');
      if (isStaticMode()) {
        setRefreshPromptCopied(false);
        setRefreshModalTarget(target);
        return;
      }
      setRefreshing(true);
      try {
        const res = await refreshDiagnosisPages(diagnosisId, target);
        if (res.run) {
          onRunStarted?.(res.run);
        } else {
          await reloadPage();
          onRunFinished();
          setRefreshNotice(`Refreshed ${(res.refreshed || [target]).join(', ')} from the current bibliography.`);
        }
      } catch (err) {
        setRefreshNotice(err instanceof Error ? err.message : 'Refresh failed.');
      } finally {
        setRefreshing(false);
      }
    },
    [diagnosisId, onRunStarted, onRunFinished, reloadPage]
  );

  const citationDisplayValue = useMemo(() => {
    const idx =
      payload && 'citations_index' in payload && payload.citations_index
        ? payload.citations_index
        : {};
    const numberMap = new Map<string, number>();
    let nextNum = 1;
    const registerText = (txt: string | undefined) => {
      if (!txt) return;
      const matches = txt.match(/P-[A-Z0-9]{6,16}/g);
      if (!matches) return;
      for (const pid of matches) {
        if (!numberMap.has(pid)) {
          numberMap.set(pid, nextNum++);
        }
      }
    };
    const registerIds = (ids: string[] | undefined) => {
      if (!ids) return;
      for (const pid of ids) {
        if (pid && !numberMap.has(pid)) {
          numberMap.set(pid, nextNum++);
        }
      }
    };

    if (payload?.page_type === 'main' && payload.hub) {
      registerText(payload.hub.overview_md);
      for (const kt of payload.hub.key_takeaways) {
        registerText(kt.takeaway);
        registerIds(kt.citations);
      }
      for (const dp of payload.hub.discipline_perspectives) {
        registerText(dp.framing);
        registerText(dp.blind_spots);
        registerIds(dp.key_citations);
      }
    } else if (
      payload &&
      (payload.page_type === 'novice' ||
        payload.page_type === 'intermediate' ||
        payload.page_type === 'expert') &&
      payload.report
    ) {
      registerText(payload.report.executive_summary_md);
      for (const mod of payload.report.modules) {
        registerText(mod.summary_takeaway);
        registerText(mod.body_md);
        registerIds(mod.key_citations);
      }
    } else if (payload && 'raw_md' in payload) {
      registerText(payload.raw_md);
    }

    // Fallback order for any remaining indexed citations
    for (const pid of Object.keys(idx)) {
      if (!numberMap.has(pid)) {
        numberMap.set(pid, nextNum++);
      }
    }

    return {
      mode: citeMode,
      citationsIndex: idx,
      numberMap,
    };
  }, [payload, citeMode]);

  if (loading && !payload) {
    return (
      <div className="dossier-page">
        <p style={{ color: 'var(--muted)' }}>Loading {page} document…</p>
      </div>
    );
  }

  if (error || !payload) {
    return (
      <div className="dossier-page">
        <button type="button" className="btn" onClick={onBack}>
          <ArrowLeft size={15} /> Back to Atlas
        </button>
        <div className="alert-banner error" style={{ marginTop: 16 }}>
          {error || 'Diagnosis not found.'}
        </div>
      </div>
    );
  }

  const { diagnosis, manifest } = payload;
  const rawMd = 'raw_md' in payload ? payload.raw_md : '';
  const bibPapers = payload.page_type === 'bibliography' ? payload.papers : [];
  const showMonitor = Boolean(activeRun && activeRun.diagnosis_id === diagnosis.id);
  const staticOnly = isStaticMode();

  return (
    <div className="dossier-page">
      {/* Shared Diagnosis Header */}
      <header className="dossier-header">
        <div className="no-print" style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: 10 }}>
          <button type="button" className="btn btn-sm" onClick={onBack}>
            <ArrowLeft size={14} /> Back to Atlas
          </button>

          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            {manifest.audit_grade && manifest.audit_score != null && (
              <button
                type="button"
                className="audit-pill"
                onClick={() => onNavigatePage('audit')}
                title="View Agent 6 independent epistemic audit scorecard"
              >
                <span className={`audit-grade grade-${manifest.audit_grade}`}>{manifest.audit_grade}</span>
                <span>Audit {manifest.audit_score.toFixed(1)}/100</span>
              </button>
            )}
            {!staticOnly && (
              <button
                type="button"
                className="btn btn-sm btn-primary"
                onClick={() => onRequestResearch(diagnosis, manifest.paper_count > 0)}
              >
                <Sparkles size={13} />
                {manifest.documents?.main?.status === 'ready' ? 'Re-research Hub' : 'Research Now'}
              </button>
            )}
          </div>
        </div>

        <div className="dossier-title-row">
          <div style={{ maxWidth: 860 }}>
            <div className="meta-row" style={{ marginBottom: 6 }}>
              <span className="tag tag-mono">Prevalence Rank #{diagnosis.prevalence_rank}</span>
              <span
                className={`tag ${
                  diagnosis.status === 'core_dsm_icd'
                    ? 'tag-core'
                    : diagnosis.status === 'contested_emerging'
                      ? 'tag-contested'
                      : 'tag-historical'
                }`}
              >
                {STATUS_LABELS[diagnosis.status]}
              </span>
              <span className="tag">
                <span
                  className="legend-dot"
                  style={{ background: CLUSTER_META[diagnosis.cluster]?.color || '#666' }}
                />
                {CLUSTER_META[diagnosis.cluster]?.label || diagnosis.cluster}
              </span>
              {diagnosis.dsm5_code && <span className="tag tag-mono">DSM-5-TR: {diagnosis.dsm5_code}</span>}
              {diagnosis.icd11_code && <span className="tag tag-mono">ICD-11: {diagnosis.icd11_code}</span>}
            </div>

            <h1 className="dossier-h1">{diagnosis.name}</h1>

            <p style={{ margin: '4px 0 0', color: 'var(--ink-secondary)', fontSize: 15, lineHeight: 1.55 }}>
              {diagnosis.short_summary}
            </p>
            <div style={{ fontSize: 12.5, color: 'var(--muted)', marginTop: 8 }}>
              <strong>Prevalence:</strong> {diagnosis.prevalence_display}
              {diagnosis.prevalence_source ? ` (${diagnosis.prevalence_source})` : ''}
              {diagnosis.hitop_spectrum ? ` · HiTOP: ${diagnosis.hitop_spectrum}` : ''}
            </div>
          </div>
        </div>
      </header>

      {/* 7-Tab Document Navigation + Freshness Signal + Utility Bar */}
      <DocumentToolbar
        diagnosisId={diagnosis.id}
        activePage={page}
        manifest={manifest}
        rawMd={rawMd}
        papers={bibPapers}
        showRawMd={showRawMd}
        onToggleRawMd={() => setShowRawMd((v) => !v)}
        citeMode={citeMode}
        onToggleCiteMode={handleToggleCiteMode}
        refreshing={refreshing}
        onRefreshPage={handleRefreshPage}
        onNavigatePage={(next) => onNavigatePage(next)}
      />

      {refreshNotice && (
        <div className="alert-banner" style={{ marginBottom: 16 }}>
          {refreshNotice}
        </div>
      )}

      {/* Live SSE Pipeline Monitor (Core Hub or On-Demand Tier job) */}
      {showMonitor && activeRun && (
        <LiveRunMonitor key={activeRun.run_id} run={activeRun} onFinished={handleRunDone} onDismiss={handleRunDone} />
      )}

      {/* Raw Markdown Source View when toggled */}
      {showRawMd && rawMd ? (
        <section className="chart-panel">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
            <div>
              <div className="kv-label">Canonical Git-Tracked Markdown Source</div>
              <strong style={{ fontFamily: 'var(--mono)', fontSize: 13 }}>
                data/dossiers/{diagnosis.id}/{manifest.documents?.[page]?.file || `${page}.md`}
              </strong>
            </div>
            <button type="button" className="btn btn-sm" onClick={() => setShowRawMd(false)}>
              Back to Rendered View
            </button>
          </div>
          <pre className="raw-markdown-view">{rawMd}</pre>
        </section>
      ) : (
        <CitationDisplayContext.Provider value={citationDisplayValue}>
          {/* Page 1: Main Diagnosis Page (Executive Hub) */}
          {payload.page_type === 'main' && (
            <MainHubPage
              payload={payload}
              diagnosisLookup={diagnosisLookup}
              health={health}
              activeRun={activeRun}
              onCiteClick={handleCiteClick}
              onNavigatePage={(next) => onNavigatePage(next)}
              onOpenDiagnosis={onOpenDiagnosis}
              onRequestResearch={onRequestResearch}
              onGenerateTier={handleGenerateTier}
              onOpenBackendModal={onOpenBackendModal}
            />
          )}

          {/* Page 2: Standalone Bibliography */}
          {payload.page_type === 'bibliography' && (
            payload.papers.length > 0 ? (
              <PaperCatalog
                papers={payload.papers}
                extractions={payload.extractions}
                highlightedPaperId={citePaperId}
              />
            ) : (
              <section className="unresearched-hero">
                <h2 style={{ fontFamily: 'var(--serif)', fontSize: 22, margin: '0 0 8px' }}>
                  No Bibliography Indexed Yet
                </h2>
                <p style={{ color: 'var(--ink-secondary)', margin: '0 0 14px' }}>
                  Literature discovery has not run yet for {diagnosis.name}.
                </p>
                <button type="button" className="btn" onClick={() => onNavigatePage('main')}>
                  <ArrowLeft size={14} /> Back to Main Hub
                </button>
              </section>
            )
          )}

          {/* Page 3: Standalone Data Analysis */}
          {payload.page_type === 'analysis' && (
            payload.analysis ? (
              <AnalysisCharts
                analysis={payload.analysis}
                edges={payload.edges}
                diagnosisLookup={diagnosisLookup}
                currentId={diagnosis.id}
                preliminary={payload.preliminary}
              />
            ) : (
              <section className="unresearched-hero">
                <h2 style={{ fontFamily: 'var(--serif)', fontSize: 22, margin: '0 0 8px' }}>
                  No Data Analysis Computed Yet
                </h2>
                <p style={{ color: 'var(--ink-secondary)', margin: '0 0 14px' }}>
                  Bibliometrics, cross-discipline citation matrix, and WEIRD geography charts appear once discovery runs.
                </p>
                <button type="button" className="btn" onClick={() => onNavigatePage('main')}>
                  <ArrowLeft size={14} /> Back to Main Hub
                </button>
              </section>
            )
          )}

          {/* Pages 4–6: Standalone Novice / Intermediate / Expert Explanations */}
          {(payload.page_type === 'novice' ||
            payload.page_type === 'intermediate' ||
            payload.page_type === 'expert') && (
            <TierExplanationPage
              payload={payload}
              health={health}
              activeRun={activeRun}
              onCiteClick={handleCiteClick}
              onNavigatePage={(next) => onNavigatePage(next)}
              onGenerateTier={handleGenerateTier}
              onOpenBackendModal={onOpenBackendModal}
            />
          )}

          {/* Page 7: Scoped Independent Audit */}
          {payload.page_type === 'audit' && (
            payload.scoped_audit ? (
              <ScopedAuditPanel
                scoped={payload.scoped_audit}
                onInspectPaper={handleCiteClick}
              />
            ) : (
              <section className="unresearched-hero">
                <h2 style={{ fontFamily: 'var(--serif)', fontSize: 22, margin: '0 0 8px' }}>
                  No Independent Audit Recorded Yet
                </h2>
                <p style={{ color: 'var(--ink-secondary)', margin: '0 0 14px' }}>
                  Agent 6 generates a transparent mechanical &amp; epistemic scorecard once the Executive Hub is synthesized.
                </p>
                <button type="button" className="btn" onClick={() => onNavigatePage('main')}>
                  <ArrowLeft size={14} /> Back to Main Hub
                </button>
              </section>
            )
          )}
        </CitationDisplayContext.Provider>
      )}

      {/* Fast Citation Inspector Popover (powered by compact citations_index!) */}
      {inspectedCite && (
        <div
          className="modal-backdrop no-print"
          role="dialog"
          aria-modal="true"
          onClick={() => setInspectedCite(null)}
        >
          <div className="modal-card" onClick={(e) => e.stopPropagation()}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 10 }}>
              <div className="meta-row">
                {citationDisplayValue.numberMap.get(inspectedCite.id) != null && (
                  <span className="tag tag-core">
                    Ref. #{citationDisplayValue.numberMap.get(inspectedCite.id)}
                  </span>
                )}
                <span className="tag tag-mono">{inspectedCite.id}</span>
                {inspectedCite.primary_discipline && (
                  <>
                    <span className="tag">{getDisciplineMeta(inspectedCite.primary_discipline).label}</span>
                    <span
                      className="tag"
                      style={{
                        color: APPROACH_META[getApproachForDiscipline(inspectedCite.primary_discipline)].color,
                      }}
                    >
                      {APPROACH_META[getApproachForDiscipline(inspectedCite.primary_discipline)].short}
                    </span>
                  </>
                )}
                {inspectedCite.epistemic_tier && EPISTEMIC_TIER_META[inspectedCite.epistemic_tier] && (
                  <span className="tag" style={{ color: EPISTEMIC_TIER_META[inspectedCite.epistemic_tier].color }}>
                    {EPISTEMIC_TIER_META[inspectedCite.epistemic_tier].label}
                  </span>
                )}
              </div>
              <button type="button" className="btn btn-icon" onClick={() => setInspectedCite(null)} aria-label="Close">
                <X size={16} />
              </button>
            </div>

            <h3 className="modal-title" style={{ marginTop: 10, fontSize: 19, lineHeight: 1.3 }}>
              {inspectedCite.title}
            </h3>
            <div style={{ fontSize: 12.5, color: 'var(--muted)', marginBottom: 12 }}>
              {inspectedCite.authors.join(', ') || 'Unknown authors'} ({inspectedCite.year || 'n.d.'})
              {inspectedCite.venue ? ` · ${inspectedCite.venue}` : ''}
              {inspectedCite.citation_count > 0 ? ` · ${inspectedCite.citation_count.toLocaleString()} citations` : ''}
            </div>

            {inspectedCite.quotes && inspectedCite.quotes.length > 0 && (
              <div style={{ marginBottom: 14 }}>
                <div className="kv-label">Verified Verbatim Excerpt(s)</div>
                {inspectedCite.quotes.map((q, idx) => (
                  <blockquote key={idx} className="quote-block">
                    “{q}”
                  </blockquote>
                ))}
              </div>
            )}

            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, flexWrap: 'wrap', marginTop: 14 }}>
              <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
                {resolvePaperLinks(inspectedCite).map((lnk) => (
                  <a
                    key={lnk.href}
                    href={lnk.href}
                    target="_blank"
                    rel="noreferrer"
                    className="btn btn-sm"
                  >
                    {lnk.label} <ExternalLink size={12} />
                  </a>
                ))}
              </div>
              <button
                type="button"
                className="btn btn-sm btn-primary"
                onClick={() => {
                  const pid = inspectedCite.id;
                  setInspectedCite(null);
                  onNavigatePage('bibliography', pid);
                }}
              >
                Open in Full Bibliography →
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Zero-CLI Refresh Options Modal (shown on read-only GitHub Pages edition) */}
      {refreshModalTarget && (
        <div
          className="modal-backdrop no-print"
          role="dialog"
          aria-modal="true"
          onClick={() => setRefreshModalTarget(null)}
        >
          <div className="modal-card" onClick={(e) => e.stopPropagation()}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 10 }}>
              <div className="meta-row">
                <span className="tag tag-contested">
                  <RefreshCw size={11} /> Page Refresh
                </span>
                <span className="tag tag-mono">{diagnosis.id}</span>
              </div>
              <button
                type="button"
                className="btn btn-icon"
                onClick={() => setRefreshModalTarget(null)}
                aria-label="Close"
              >
                <X size={16} />
              </button>
            </div>

            <h3 className="modal-title" style={{ marginTop: 10, fontSize: 20 }}>
              Refresh {refreshModalTarget === 'all_stale' ? 'All Outdated Pages' : `${refreshModalTarget} Page`} for{' '}
              {diagnosis.short_name}
            </h3>
            <p style={{ fontSize: 13, color: 'var(--ink-secondary)', lineHeight: 1.55, margin: '0 0 12px' }}>
              You are browsing the read-only GitHub Pages edition (no local terminal needed). Choose the easiest way to
              regenerate{' '}
              <strong>
                {refreshModalTarget === 'all_stale' ? 'all outdated pages' : `the ${refreshModalTarget} page`}
              </strong>{' '}
              from the latest <strong>{manifest.paper_count}-work</strong> bibliography:
            </p>

            {(() => {
              const staleList = (['analysis', 'main', 'novice', 'intermediate', 'expert', 'audit'] as DocType[]).filter(
                (dt) => manifest.documents?.[dt]?.status === 'stale'
              );
              const chatMsg =
                refreshModalTarget === 'all_stale'
                  ? `Refresh all outdated pages (${staleList.join(', ') || 'main, analysis, audit'}) for ${diagnosis.name} (${diagnosis.id}) using the updated relevance-triaged bibliography and push to GitHub Pages.`
                  : `Refresh the ${refreshModalTarget} page for ${diagnosis.name} (${diagnosis.id}) using the updated relevance-triaged bibliography and push to GitHub Pages.`;

              return (
                <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
                  <div className="alert-banner" style={{ margin: 0 }}>
                    <strong>Option 1 (Fastest — Zero Local Setup): Ask Antigravity in Chat</strong>
                    <p style={{ margin: '6px 0 10px', fontSize: 12.5, color: 'var(--ink-secondary)' }}>
                      Copy this exact request and paste it into your Antigravity chat:
                    </p>
                    <div
                      style={{
                        fontFamily: 'var(--mono)',
                        fontSize: 11.5,
                        background: 'var(--surface)',
                        border: '1px solid var(--border)',
                        borderRadius: 'var(--radius-sm)',
                        padding: '8px 10px',
                        marginBottom: 8,
                        color: 'var(--ink)',
                      }}
                    >
                      {chatMsg}
                    </div>
                    <button
                      type="button"
                      id="btn-copy-refresh-prompt"
                      className="btn btn-sm btn-primary"
                      onClick={() => {
                        navigator.clipboard?.writeText(chatMsg).catch(() => {});
                        setRefreshPromptCopied(true);
                      }}
                    >
                      {refreshPromptCopied ? <Check size={12} /> : <Copy size={12} />}
                      {refreshPromptCopied ? 'Copied to Clipboard!' : 'Copy Refresh Request'}
                    </button>
                  </div>

                  <div className="alert-banner" style={{ margin: 0 }}>
                    <strong>Option 2: Run External Gemini / Claude Handoff via GitHub</strong>
                    <p style={{ margin: '6px 0 8px', fontSize: 12.5, color: 'var(--ink-secondary)' }}>
                      Open the diagnosis handoff folder on GitHub to run Deep Research Scout, Hub Synthesis, or Audit
                      with your Gemini/Claude subscription and upload the JSON to <code>handoff/to_review/</code>.
                    </p>
                    <a
                      href={`https://github.com/GigaClutch/nosology-atlas/tree/main/handoff`}
                      target="_blank"
                      rel="noreferrer"
                      className="btn btn-sm"
                    >
                      Open Handoff Folder on GitHub <ExternalLink size={12} />
                    </a>
                  </div>

                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 4 }}>
                    <button
                      type="button"
                      className="btn btn-sm"
                      onClick={() => {
                        setRefreshModalTarget(null);
                        onOpenBackendModal();
                      }}
                    >
                      Or Connect Live Backend…
                    </button>
                    <button type="button" className="btn btn-sm" onClick={() => setRefreshModalTarget(null)}>
                      Close
                    </button>
                  </div>
                </div>
              );
            })()}
          </div>
        </div>
      )}
    </div>
  );
}
