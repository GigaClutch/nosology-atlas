import { useEffect, useMemo, useState } from 'react';
import {
  ArrowLeft,
  BarChart3,
  BookOpen,
  FileText,
  Network,
  ShieldCheck,
  Sparkles,
  X,
} from 'lucide-react';
import { fetchDossier, IS_STATIC_MODE } from '../api';
import { AuditPanel } from '../components/AuditPanel';
import { AnalysisCharts } from '../components/Charts/AnalysisCharts';
import { LiveRunMonitor } from '../components/LiveRunMonitor';
import { PaperCatalog } from '../components/PaperCatalog';
import type {
  DiagnosisNode,
  DossierBundle,
  PaperRecord,
  ReaderLevel,
  ResearchRun,
} from '../types';
import {
  CLUSTER_META,
  DISCIPLINE_META,
  EPISTEMIC_TIER_META,
  RELATIONSHIP_LABELS,
  RichMarkdown,
  STATUS_LABELS,
} from '../utils/format';

interface DossierViewProps {
  diagnosisId: string;
  allDiagnoses: DiagnosisNode[];
  activeRun: ResearchRun | null;
  onBack: () => void;
  onOpenDiagnosis: (id: string) => void;
  onRequestResearch: (node: DiagnosisNode, hasExistingRun: boolean) => void;
  onRunFinished: () => void;
}

type DossierTab = 'report' | 'analysis' | 'literature' | 'audit' | 'comorbidities';

export function DossierView({
  diagnosisId,
  allDiagnoses,
  activeRun,
  onBack,
  onOpenDiagnosis,
  onRequestResearch,
  onRunFinished,
}: DossierViewProps) {
  const [bundle, setBundle] = useState<DossierBundle | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [tab, setTab] = useState<DossierTab>('report');
  const [readerLevel, setReaderLevel] = useState<ReaderLevel>('intermediate');
  const [activeModId, setActiveModId] = useState<string>('validity_state_of_research');
  const [inspectedPaper, setInspectedPaper] = useState<PaperRecord | null>(null);
  const [highlightPaperId, setHighlightPaperId] = useState<string | null>(null);

  const diagnosisLookup = useMemo(() => new Map(allDiagnoses.map((d) => [d.id, d])), [allDiagnoses]);

  const reloadDossier = async () => {
    setLoading(true);
    setError('');
    try {
      const data = await fetchDossier(diagnosisId);
      setBundle(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load diagnosis dossier.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    reloadDossier();
    setTab('report');
    setInspectedPaper(null);
  }, [diagnosisId]);

  useEffect(() => {
    if (tab !== 'report' || !bundle?.report?.modules?.length) return;
    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries
          .filter((e) => e.isIntersecting)
          .sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
        if (visible.length > 0) {
          const mid = visible[0].target.id.replace(/^mod-/, '');
          if (mid) setActiveModId(mid);
        }
      },
      { rootMargin: '-120px 0px -55% 0px', threshold: 0.05 }
    );
    for (const mod of bundle.report.modules) {
      const el = document.getElementById(`mod-${mod.module_id}`);
      if (el) observer.observe(el);
    }
    return () => observer.disconnect();
  }, [tab, bundle?.report?.modules]);

  const paperMap = useMemo(
    () => new Map((bundle?.papers || []).map((p) => [p.id, p])),
    [bundle?.papers]
  );
  const extMap = useMemo(
    () => new Map((bundle?.extractions || []).map((e) => [e.paper_id, e])),
    [bundle?.extractions]
  );

  const handleCiteClick = (paperId: string) => {
    const found = paperMap.get(paperId);
    if (found) {
      setInspectedPaper(found);
    } else {
      setHighlightPaperId(paperId);
      setTab('literature');
    }
  };

  const handleRunDone = () => {
    reloadDossier();
    onRunFinished();
  };

  if (loading) {
    return (
      <div className="dossier-page">
        <p style={{ color: 'var(--muted)' }}>Loading diagnosis dossier…</p>
      </div>
    );
  }

  if (error || !bundle) {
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

  const { diagnosis, edges, report, analysis, audit, papers, extractions } = bundle;
  const hasReport = Boolean(report && analysis && audit);
  const showMonitor = Boolean(activeRun && activeRun.diagnosis_id === diagnosis.id);

  return (
    <div className="dossier-page">
      {/* Header */}
      <header className="dossier-header">
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: 10 }}>
          <button type="button" className="btn btn-sm" onClick={onBack}>
            <ArrowLeft size={14} /> Back to Atlas
          </button>
          <div className="meta-row">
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
          </div>
        </div>

        <div className="dossier-title-row">
          <div>
            <h1 className="dossier-h1">{diagnosis.name}</h1>
            <div style={{ fontSize: 13.5, color: 'var(--muted)', display: 'flex', flexWrap: 'wrap', gap: '6px 16px' }}>
              <span>
                <strong>Prevalence:</strong> {diagnosis.prevalence_display}
              </span>
              {diagnosis.dsm5_code && (
                <span>
                  <strong>DSM-5-TR:</strong> <code>{diagnosis.dsm5_code}</code>
                </span>
              )}
              {diagnosis.icd11_code && (
                <span>
                  <strong>ICD-11:</strong> <code>{diagnosis.icd11_code}</code>
                </span>
              )}
              {diagnosis.hitop_spectrum && (
                <span>
                  <strong>HiTOP:</strong> {diagnosis.hitop_spectrum}
                </span>
              )}
            </div>
          </div>

          {!IS_STATIC_MODE && (
            <button
              type="button"
              id="btn-dossier-research"
              className="btn btn-primary"
              onClick={() => onRequestResearch(diagnosis, hasReport)}
            >
              <Sparkles size={15} />
              {hasReport ? 'Re-run / Deepen Research' : 'Research This Diagnosis'}
            </button>
          )}
        </div>
      </header>

      {/* Live SSE Pipeline Monitor when active */}
      {showMonitor && activeRun && <LiveRunMonitor run={activeRun} onFinished={handleRunDone} />}

      {/* Unresearched Landing View */}
      {!hasReport && (
        <section className="unresearched-hero">
          <div className="kv-label">Baseline Nosology Profile · Not Yet Researched</div>
          <h2 style={{ fontFamily: 'var(--serif)', fontSize: 25, margin: '6px 0 10px' }}>
            Generate an Interdisciplinary Meta-Research Dossier
          </h2>
          <p className="prose" style={{ fontSize: 16, maxWidth: 760 }}>
            {diagnosis.short_summary}
          </p>

          <div className="agent-flow-list">
            <div className="agent-step-box">
              <strong>Agent 2 · Discovery</strong>
              6-track search across OpenAlex &amp; Europe PMC covering clinical, neurobiology, psychology, sociology, philosophy, and fringe/critical accounts.
            </div>
            <div className="agent-step-box">
              <strong>Agent 3 · Extraction</strong>
              Reads open-access full texts &amp; abstracts, extracting structured findings, BPS weights, comorbidities, and verbatim verified quotes.
            </div>
            <div className="agent-step-box">
              <strong>Agent 5 · Data Analysis</strong>
              Computes publication timelines, empirical cross-discipline citation matrices, WEIRD bias index, and evidence pyramids.
            </div>
            <div className="agent-step-box">
              <strong>Agent 4 · Synthesis</strong>
              Authors all 11 modules synchronized across Novice, Intermediate, and Expert reading tiers with strict inline citations.
            </div>
            <div className="agent-step-box">
              <strong>Agent 6 · Audit</strong>
              Verifies 100% of citation IDs, checks verbatim quotes, audits disciplinary &amp; fringe fairness, and publishes an Audit Scorecard.
            </div>
          </div>

          {IS_STATIC_MODE ? (
            <div className="alert-banner">
              This is a read-only static export. Run Nosology Atlas locally with your LLM API key to trigger live 6-agent research on unresearched diagnoses.
            </div>
          ) : (
            <button
              type="button"
              className="btn btn-primary"
              onClick={() => onRequestResearch(diagnosis, false)}
            >
              <Sparkles size={16} /> Launch 6-Agent Research Pipeline
            </button>
          )}
        </section>
      )}

      {/* Researched Full Dossier Toolbar & Content */}
      {hasReport && report && analysis && audit && (
        <>
          <div className="dossier-toolbar">
            <div className="segmented" role="tablist" aria-label="Dossier sections">
              <button
                type="button"
                role="tab"
                aria-selected={tab === 'report'}
                className={tab === 'report' ? 'active' : ''}
                onClick={() => setTab('report')}
              >
                <BookOpen size={13} style={{ marginRight: 5, verticalAlign: -2 }} />
                Report (11 Modules)
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={tab === 'analysis'}
                className={tab === 'analysis' ? 'active' : ''}
                onClick={() => setTab('analysis')}
              >
                <BarChart3 size={13} style={{ marginRight: 5, verticalAlign: -2 }} />
                Data Analysis
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={tab === 'literature'}
                className={tab === 'literature' ? 'active' : ''}
                onClick={() => setTab('literature')}
              >
                <FileText size={13} style={{ marginRight: 5, verticalAlign: -2 }} />
                Literature ({papers.length})
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={tab === 'audit'}
                className={tab === 'audit' ? 'active' : ''}
                onClick={() => setTab('audit')}
              >
                <ShieldCheck size={13} style={{ marginRight: 5, verticalAlign: -2 }} />
                Audit Trail
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={tab === 'comorbidities'}
                className={tab === 'comorbidities' ? 'active' : ''}
                onClick={() => setTab('comorbidities')}
              >
                <Network size={13} style={{ marginRight: 5, verticalAlign: -2 }} />
                Comorbidities ({edges.length})
              </button>
            </div>

            <div style={{ display: 'flex', alignItems: 'center', gap: 12, flexWrap: 'wrap' }}>
              {tab === 'report' && (
                <div className="reader-level-group">
                  <span className="reader-level-label">Reader Level</span>
                  <div className="segmented" role="radiogroup" aria-label="Reader understanding level">
                    {(['novice', 'intermediate', 'expert'] as ReaderLevel[]).map((lvl) => (
                      <button
                        key={lvl}
                        type="button"
                        role="radio"
                        aria-checked={readerLevel === lvl}
                        className={readerLevel === lvl ? 'active' : ''}
                        onClick={() => setReaderLevel(lvl)}
                        style={{ textTransform: 'capitalize' }}
                      >
                        {lvl}
                      </button>
                    ))}
                  </div>
                </div>
              )}

              <button
                type="button"
                className="audit-pill"
                onClick={() => setTab('audit')}
                title="Inspect full Agent 6 Audit Scorecard"
              >
                <span className={`audit-grade grade-${audit.grade}`}>{audit.grade}</span>
                <span>Audit {audit.overall_score.toFixed(0)}/100</span>
              </button>
            </div>
          </div>

          {/* Executive Indicator Strip */}
          {tab === 'report' && (
            <>
              <div className="metrics-strip">
                <div className="metric-panel">
                  <div className="metric-panel-label">Construct Validity Index</div>
                  <div className="metric-panel-value">
                    {report.validity_index.toFixed(0)}
                    <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
                  </div>
                  <div className="meter-track">
                    <div className="meter-fill" style={{ width: `${report.validity_index}%`, background: 'var(--grade-a)' }} />
                  </div>
                </div>

                <div className="metric-panel">
                  <div className="metric-panel-label">Controversy Index</div>
                  <div className="metric-panel-value">
                    {report.controversy_index.toFixed(0)}
                    <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
                  </div>
                  <div className="meter-track">
                    <div className="meter-fill" style={{ width: `${report.controversy_index}%`, background: 'var(--social)' }} />
                  </div>
                </div>

                <div className="metric-panel">
                  <div className="metric-panel-label">Biopsychosocial Balance</div>
                  <div style={{ fontFamily: 'var(--mono)', fontSize: 13, fontWeight: 600, marginBottom: 10 }}>
                    B {Math.round(report.bps_overall.bio * 100)}% · P {Math.round(report.bps_overall.psycho * 100)}% · S{' '}
                    {Math.round(report.bps_overall.social * 100)}%
                  </div>
                  <div className="meter-track">
                    <div style={{ width: `${report.bps_overall.bio * 100}%`, background: 'var(--bio)' }} />
                    <div style={{ width: `${report.bps_overall.psycho * 100}%`, background: 'var(--psycho)' }} />
                    <div style={{ width: `${report.bps_overall.social * 100}%`, background: 'var(--social)' }} />
                  </div>
                </div>

                <div className="metric-panel">
                  <div className="metric-panel-label">Interdisciplinary Cohesion</div>
                  <div className="metric-panel-value">
                    {report.interdisciplinary_cohesion.toFixed(0)}
                    <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
                  </div>
                  <div className="meter-track">
                    <div className="meter-fill" style={{ width: `${report.interdisciplinary_cohesion}%` }} />
                  </div>
                </div>
              </div>

              {/* 2-Column Editorial Report */}
              <div className="report-layout">
                <nav className="report-toc" aria-label="Report modules">
                  <div className="report-toc-title">Dossier Modules</div>
                  {report.modules.map((mod, idx) => (
                    <button
                      key={mod.module_id}
                      type="button"
                      className={`toc-link ${activeModId === mod.module_id ? 'active' : ''}`}
                      onClick={() => {
                        setActiveModId(mod.module_id);
                        document.getElementById(`mod-${mod.module_id}`)?.scrollIntoView({ behavior: 'smooth' });
                      }}
                    >
                      {idx + 1}. {mod.title}
                    </button>
                  ))}
                </nav>

                <div className="report-body">
                  <section className="exec-summary-box">
                    <div className="module-kicker">
                      Executive Synthesis · {readerLevel.toUpperCase()} Edition
                    </div>
                    <RichMarkdown
                      text={report.executive_summary[readerLevel]}
                      onCiteClick={handleCiteClick}
                    />
                  </section>

                  {report.modules.map((mod, idx) => {
                    const prose =
                      readerLevel === 'novice'
                        ? mod.novice_md
                        : readerLevel === 'expert'
                          ? mod.expert_md
                          : mod.intermediate_md;
                    return (
                      <article key={mod.module_id} id={`mod-${mod.module_id}`} className="module-article">
                        <div className="module-kicker">Module {String(idx + 1).padStart(2, '0')}</div>
                        <h2 className="module-h2">{mod.title}</h2>
                        <div className="module-takeaway">{mod.summary_takeaway}</div>

                        <RichMarkdown text={prose} onCiteClick={handleCiteClick} />

                        {/* Module 5 Signature Extra: Structured 7-Discipline Perspectives */}
                        {mod.discipline_perspectives && mod.discipline_perspectives.length > 0 && (
                          <div className="perspective-grid">
                            {mod.discipline_perspectives.map((dp, i) => (
                              <div key={i} className="perspective-card">
                                <h4>
                                  <span
                                    className="legend-dot"
                                    style={{
                                      background: DISCIPLINE_META[dp.discipline]?.color || 'var(--accent)',
                                      marginRight: 7,
                                    }}
                                  />
                                  {DISCIPLINE_META[dp.discipline]?.label || dp.discipline}
                                </h4>
                                <div style={{ fontSize: 12.5, lineHeight: 1.5, color: 'var(--ink-secondary)', marginBottom: 6 }}>
                                  <strong style={{ color: 'var(--ink)' }}>Framing:</strong>
                                  <div style={{ fontSize: 12.5, marginTop: 2 }}>
                                    <RichMarkdown text={dp.framing} onCiteClick={handleCiteClick} />
                                  </div>
                                </div>
                                <p>
                                  <strong>Methods:</strong> {dp.primary_methods}
                                </p>
                                <div style={{ fontSize: 12.5, lineHeight: 1.5, color: 'var(--ink-secondary)', marginTop: 6 }}>
                                  <strong style={{ color: 'var(--ink)' }}>Blind Spots:</strong>
                                  <div style={{ fontSize: 12.5, marginTop: 2 }}>
                                    <RichMarkdown text={dp.blind_spots} onCiteClick={handleCiteClick} />
                                  </div>
                                </div>
                              </div>
                            ))}
                          </div>
                        )}

                        {/* Module 6 Signature Extra: Mainstream vs. Heterodox vs. Fringe Table */}
                        {mod.theory_comparisons && mod.theory_comparisons.length > 0 && (
                          <div style={{ overflowX: 'auto', marginTop: 20 }}>
                            <table className="data-table">
                              <thead>
                                <tr>
                                  <th>Theory / Model</th>
                                  <th>Epistemic Tier</th>
                                  <th>Core Claim</th>
                                  <th>Evidence Status &amp; Mainstream Response</th>
                                </tr>
                              </thead>
                              <tbody>
                                {mod.theory_comparisons.map((tc, i) => {
                                  const meta = EPISTEMIC_TIER_META[tc.tier];
                                  return (
                                    <tr key={i} style={{ cursor: 'default' }}>
                                      <td style={{ fontWeight: 600, minWidth: 150 }}>{tc.theory_name}</td>
                                      <td>
                                        <span className="tag" style={{ color: meta?.color || 'var(--ink)' }}>
                                          {meta?.label || tc.tier}
                                        </span>
                                      </td>
                                      <td style={{ fontSize: 12.5 }}>{tc.core_claim}</td>
                                      <td style={{ fontSize: 12.5 }}>
                                        <div>{tc.evidence_status}</div>
                                        {tc.mainstream_response && (
                                          <div style={{ color: 'var(--muted)', marginTop: 4 }}>
                                            <em>Mainstream view:</em> {tc.mainstream_response}
                                          </div>
                                        )}
                                      </td>
                                    </tr>
                                  );
                                })}
                              </tbody>
                            </table>
                          </div>
                        )}
                      </article>
                    );
                  })}
                </div>
              </div>
            </>
          )}

          {tab === 'analysis' && (
            <AnalysisCharts
              analysis={analysis}
              edges={edges}
              diagnosisLookup={diagnosisLookup}
              currentId={diagnosis.id}
            />
          )}

          {tab === 'literature' && (
            <PaperCatalog
              papers={papers}
              extractions={extractions}
              highlightedPaperId={highlightPaperId}
            />
          )}

          {tab === 'audit' && <AuditPanel audit={audit} onInspectPaper={handleCiteClick} />}
        </>
      )}

      {/* Comorbidities Table (shown either as tab on researched dossiers OR below unresearched CTA) */}
      {(tab === 'comorbidities' || !hasReport) && (
        <section style={{ marginTop: hasReport ? 0 : 12 }}>
          <h2 style={{ fontFamily: 'var(--serif)', fontSize: 22, marginBottom: 12 }}>
            Comorbidity &amp; Nosological Network ({edges.length} Linked Conditions)
          </h2>
          <table className="data-table">
            <thead>
              <tr>
                <th>Linked Condition</th>
                <th>Relationship</th>
                <th>Likelihood / Odds Ratio</th>
                <th>Evidence Source</th>
                <th>Context</th>
              </tr>
            </thead>
            <tbody>
              {edges.map((edge) => {
                const otherId = edge.source_id === diagnosis.id ? edge.target_id : edge.source_id;
                const other = diagnosisLookup.get(otherId);
                return (
                  <tr key={edge.id} onClick={() => onOpenDiagnosis(otherId)}>
                    <td style={{ fontWeight: 600 }}>{other?.name || otherId}</td>
                    <td>{RELATIONSHIP_LABELS[edge.relationship_type]}</td>
                    <td style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>
                      {edge.odds_ratio != null ? `OR ${edge.odds_ratio}` : ''}
                      {edge.odds_ratio != null && edge.co_occurrence_pct != null ? ' · ' : ''}
                      {edge.co_occurrence_pct != null ? `${edge.co_occurrence_pct}%` : ''}
                      {edge.odds_ratio == null && edge.co_occurrence_pct == null
                        ? `${Math.round(edge.likelihood_score * 100)}% index`
                        : ''}
                    </td>
                    <td>
                      <span
                        className={`tag ${
                          edge.evidence_source === 'literature_verified' ? 'tag-researched' : ''
                        }`}
                      >
                        {edge.evidence_source === 'literature_verified'
                          ? `Literature Verified (${edge.supporting_paper_ids.length})`
                          : 'Baseline Nosology'}
                      </span>
                    </td>
                    <td style={{ fontSize: 12.5, color: 'var(--ink-secondary)' }}>{edge.description}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </section>
      )}

      {/* Inline Paper Citation Inspector Modal */}
      {inspectedPaper && (
        <div
          className="modal-backdrop"
          role="dialog"
          aria-modal="true"
          onClick={() => setInspectedPaper(null)}
        >
          <div className="modal-card" onClick={(e) => e.stopPropagation()}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
              <span className="tag tag-mono">{inspectedPaper.id}</span>
              <button
                type="button"
                className="btn btn-icon"
                onClick={() => setInspectedPaper(null)}
                aria-label="Close source preview"
              >
                <X size={16} />
              </button>
            </div>
            <h3 style={{ fontFamily: 'var(--serif)', fontSize: 20, margin: '4px 0 6px', lineHeight: 1.25 }}>
              {inspectedPaper.title}
            </h3>
            <div style={{ fontSize: 12.5, color: 'var(--muted)', marginBottom: 12 }}>
              {inspectedPaper.authors.join(', ')} ({inspectedPaper.year || 'n.d.'}) — {inspectedPaper.venue}
              {inspectedPaper.doi ? ` · DOI: ${inspectedPaper.doi}` : ''}
            </div>
            {extMap.get(inspectedPaper.id)?.verbatim_excerpts
              .filter((q) => q.verified)
              .map((q, i) => (
                <blockquote key={i} className="quote-block">
                  “{q.quote}”
                </blockquote>
              ))}
            {inspectedPaper.abstract && (
              <p style={{ fontSize: 13, lineHeight: 1.55, color: 'var(--ink-secondary)', marginTop: 10 }}>
                {inspectedPaper.abstract.slice(0, 650)}
                {inspectedPaper.abstract.length > 650 ? '…' : ''}
              </p>
            )}
            <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: 14 }}>
              <button
                type="button"
                className="btn btn-sm"
                onClick={() => {
                  setHighlightPaperId(inspectedPaper.id);
                  setInspectedPaper(null);
                  setTab('literature');
                }}
              >
                View in Literature Catalog
              </button>
              {inspectedPaper.url && (
                <a className="btn btn-sm btn-primary" href={inspectedPaper.url} target="_blank" rel="noreferrer">
                  Open Original Paper
                </a>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
