import { ArrowRight, BarChart3, BookMarked, Network, ShieldCheck, Sparkles } from 'lucide-react';
import { isStaticMode } from '../../api';
import type {
  DiagnosisNode,
  DocType,
  HealthPayload,
  MainPagePayload,
  ReaderLevel,
  ResearchRun,
} from '../../types';
import {
  APPROACH_META,
  EPISTEMIC_TIER_META,
  RELATIONSHIP_LABELS,
  docPageHref,
  getApproachForDiscipline,
  getDisciplineMeta,
} from '../../utils/format';
import { CiteChip, RichMarkdown } from '../../utils/CitationContext';
import { TierCardsStrip } from './TierCardsStrip';
import { MetricInfo } from '../MetricInfo';

interface MainHubPageProps {
  payload: MainPagePayload;
  diagnosisLookup: Map<string, DiagnosisNode>;
  health: HealthPayload | null;
  activeRun: ResearchRun | null;
  onCiteClick: (paperId: string) => void;
  onNavigatePage: (page: DocType) => void;
  onOpenDiagnosis: (id: string) => void;
  onRequestResearch: (node: DiagnosisNode, hasExisting: boolean) => void;
  onGenerateTier: (tier: ReaderLevel) => Promise<void>;
  onOpenBackendModal: () => void;
}

export function MainHubPage({
  payload,
  diagnosisLookup,
  health,
  activeRun,
  onCiteClick,
  onNavigatePage,
  onOpenDiagnosis,
  onRequestResearch,
  onGenerateTier,
  onOpenBackendModal,
}: MainHubPageProps) {
  const { diagnosis, manifest, hub, edges, audit_base } = payload;
  const staticOnly = isStaticMode();

  const bibStatus = manifest.documents?.bibliography?.status;
  const anStatus = manifest.documents?.analysis?.status;
  const hasPreliminaryData =
    !hub && (bibStatus === 'preliminary' || bibStatus === 'ready' || anStatus === 'preliminary' || anStatus === 'ready');

  const depthScore = manifest.research_depth_score ?? diagnosis.research_depth_score ?? null;
  const depthTier = manifest.research_depth_tier || diagnosis.research_depth_tier || '';
  const extractedCount = manifest.extracted_count ?? diagnosis.extracted_count ?? 0;

  return (
    <div className="hub-stack">
      {/* Case A: Full Executive Hub ready */}
      {hub ? (
        <>
          {/* 5-Card Executive Metric Strip with Hover & Modal Transparency */}
          <div className="metrics-strip metrics-strip-5">
            <div className="metric-panel">
              <div className="metric-panel-label">
                <span>Construct Validity Index</span>
                <MetricInfo
                  metricId="validity_index"
                  liveContextTitle={`${diagnosis.short_name} — Validity Index`}
                  liveRows={[
                    { label: 'Computed Validity Index', value: `${hub.validity_index.toFixed(1)} / 100` },
                    { label: 'Nosological Status', value: diagnosis.status.replace(/_/g, ' ') },
                    { label: 'Deeply Extracted Works', value: `${extractedCount || manifest.paper_count}` },
                  ]}
                />
              </div>
              <div className="metric-panel-value">
                {hub.validity_index.toFixed(1)}
                <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
              </div>
              <div className="meter-track">
                <div className="meter-fill" style={{ width: `${hub.validity_index}%`, background: 'var(--grade-a)' }} />
              </div>
            </div>

            <div className="metric-panel">
              <div className="metric-panel-label">
                <span>Controversy &amp; Debate</span>
                <MetricInfo
                  metricId="controversy_index"
                  liveContextTitle={`${diagnosis.short_name} — Controversy Index`}
                  liveRows={[
                    { label: 'Computed Controversy Index', value: `${hub.controversy_index.toFixed(1)} / 100` },
                    { label: 'Theories Compared', value: `${hub.theory_comparisons.length}` },
                  ]}
                />
              </div>
              <div className="metric-panel-value">
                {hub.controversy_index.toFixed(1)}
                <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
              </div>
              <div className="meter-track">
                <div className="meter-fill" style={{ width: `${hub.controversy_index}%`, background: 'var(--social)' }} />
              </div>
            </div>

            <div className="metric-panel">
              <div className="metric-panel-label">
                <span>Biopsychosocial Balance</span>
                <MetricInfo
                  metricId="bps_balance"
                  liveContextTitle={`${diagnosis.short_name} — Corpus Causal Weighting`}
                  liveRows={[
                    { label: 'Biological Emphasis', value: `${Math.round(hub.bps_overall.bio * 100)}%` },
                    { label: 'Psychological Emphasis', value: `${Math.round(hub.bps_overall.psycho * 100)}%` },
                    { label: 'Social / Structural Emphasis', value: `${Math.round(hub.bps_overall.social * 100)}%` },
                  ]}
                />
              </div>
              <div style={{ fontSize: 12, fontFamily: 'var(--mono)', marginBottom: 8 }}>
                <span style={{ color: 'var(--bio)' }}>Bio {Math.round(hub.bps_overall.bio * 100)}%</span> ·{' '}
                <span style={{ color: 'var(--psycho)' }}>Psy {Math.round(hub.bps_overall.psycho * 100)}%</span> ·{' '}
                <span style={{ color: 'var(--social)' }}>Soc {Math.round(hub.bps_overall.social * 100)}%</span>
              </div>
              <div className="meter-track" style={{ height: 9 }}>
                <div style={{ width: `${hub.bps_overall.bio * 100}%`, background: 'var(--bio)' }} />
                <div style={{ width: `${hub.bps_overall.psycho * 100}%`, background: 'var(--psycho)' }} />
                <div style={{ width: `${hub.bps_overall.social * 100}%`, background: 'var(--social)' }} />
              </div>
            </div>

            <div className="metric-panel">
              <div className="metric-panel-label">
                <span>Interdisciplinary Cohesion</span>
                <MetricInfo
                  metricId="interdisciplinary_cohesion"
                  liveContextTitle={`${diagnosis.short_name} — Cross-Discipline Citation Flow`}
                  liveRows={[
                    { label: 'Cross-Discipline Cohesion', value: `${(manifest.interdisciplinary_cohesion ?? hub.interdisciplinary_cohesion).toFixed(1)} / 100` },
                    { label: 'Disciplinary Silo Index', value: `${(100 - (manifest.interdisciplinary_cohesion ?? hub.interdisciplinary_cohesion)).toFixed(1)}%` },
                    { label: 'Total Surveyed Works', value: `${manifest.paper_count}` },
                  ]}
                />
              </div>
              <div className="metric-panel-value">
                {(manifest.interdisciplinary_cohesion ?? hub.interdisciplinary_cohesion).toFixed(1)}
                <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
              </div>
              <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>
                Silo rate {(100 - (manifest.interdisciplinary_cohesion ?? hub.interdisciplinary_cohesion)).toFixed(0)}% · 7-field graph
              </div>
            </div>

            <div className="metric-panel">
              <div className="metric-panel-label">
                <span>Research Depth Score</span>
                <MetricInfo
                  metricId="research_depth_score"
                  liveContextTitle={`${diagnosis.short_name} — Research Depth Summary`}
                  liveRows={[
                    { label: 'Depth Score & Tier', value: depthScore != null ? `${depthScore.toFixed(1)} / 100 (${depthTier})` : 'Pending' },
                    { label: 'Total Surveyed Works', value: `${manifest.paper_count}` },
                    { label: 'Deeply Extracted Core', value: `${extractedCount}` },
                    { label: 'Open-Access Full Texts', value: `${manifest.full_text_count}` },
                  ]}
                />
              </div>
              <div className="metric-panel-value" style={{ display: 'flex', alignItems: 'baseline', gap: 6, flexWrap: 'wrap' }}>
                {depthScore != null ? (
                  <>
                    <span>
                      {depthScore.toFixed(1)}
                      <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
                    </span>
                    {depthTier && <span className={`depth-pill depth-${depthTier.toLowerCase()}`}>{depthTier}</span>}
                  </>
                ) : (
                  <span style={{ fontSize: 16, color: 'var(--muted)' }}>{manifest.paper_count} works</span>
                )}
              </div>
              <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>
                {manifest.paper_count} scanned · {extractedCount || manifest.paper_count} extracted · {manifest.full_text_count} OA FT
              </div>
            </div>
          </div>

          {/* Executive Overview Prose */}
          <section className="exec-summary-box">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 10, marginBottom: 10 }}>
              <div className="kv-label" style={{ margin: 0 }}>
                Executive Overview · Hover or click any citation to inspect the verified source
              </div>
              {audit_base && (
                <button
                  type="button"
                  className="audit-pill"
                  onClick={() => onNavigatePage('audit')}
                >
                  <span className={`audit-grade grade-${audit_base.grade}`}>{audit_base.grade}</span>
                  <span>Base Audit {audit_base.overall_score.toFixed(1)}/100</span>
                </button>
              )}
            </div>
            <RichMarkdown text={hub.overview_md} onCiteClick={onCiteClick} />
          </section>

          {/* Prominent 3-Card Reading-Level Explanations Strip (On-Demand) */}
          <TierCardsStrip
            diagnosisId={diagnosis.id}
            diagnosisName={diagnosis.short_name}
            manifest={manifest}
            health={health}
            activeRun={activeRun}
            canGenerate={manifest.paper_count > 0}
            onOpenTier={(t) => onNavigatePage(t)}
            onGenerateTier={onGenerateTier}
            onOpenBackendModal={onOpenBackendModal}
          />

          {/* Quick Jump Cards to Companion Documents (Bibliography, Data Analysis, Audit) */}
          <section className="companion-docs-strip">
            <a
              href={docPageHref(diagnosis.id, 'bibliography')}
              className="companion-doc-card"
              onClick={(e) => {
                if (!e.metaKey && !e.ctrlKey && !e.shiftKey) {
                  e.preventDefault();
                  onNavigatePage('bibliography');
                }
              }}
            >
              <BookMarked size={18} style={{ color: 'var(--accent)' }} />
              <div style={{ flex: 1 }}>
                <strong>Separate Bibliography ({manifest.paper_count} Sources)</strong>
                <span>Filterable catalog with verbatim excerpts, DOIs, and BibTeX export</span>
              </div>
              <ArrowRight size={15} />
            </a>

            <a
              href={docPageHref(diagnosis.id, 'analysis')}
              className="companion-doc-card"
              onClick={(e) => {
                if (!e.metaKey && !e.ctrlKey && !e.shiftKey) {
                  e.preventDefault();
                  onNavigatePage('analysis');
                }
              }}
            >
              <BarChart3 size={18} style={{ color: 'var(--psycho)' }} />
              <div style={{ flex: 1 }}>
                <strong>Quantitative Data Analysis</strong>
                <span>Cross-discipline citation matrix, BPS shifts, WEIRD bias &amp; study designs</span>
              </div>
              <ArrowRight size={15} />
            </a>

            <a
              href={docPageHref(diagnosis.id, 'audit')}
              className="companion-doc-card"
              onClick={(e) => {
                if (!e.metaKey && !e.ctrlKey && !e.shiftKey) {
                  e.preventDefault();
                  onNavigatePage('audit');
                }
              }}
            >
              <ShieldCheck size={18} style={{ color: 'var(--grade-a)' }} />
              <div style={{ flex: 1 }}>
                <strong>Epistemic Audit Scorecard</strong>
                <span>Claim spot-checks, quote verification, caveats &amp; provenance</span>
              </div>
              <ArrowRight size={15} />
            </a>
          </section>

          {/* 11-Dimension Scannable Key Takeaways */}
          {hub.key_takeaways.length > 0 && (
            <section className="chart-panel">
              <div style={{ marginBottom: 14 }}>
                <div className="kv-label">11-Dimension Research Snapshot</div>
                <h2 className="chart-title" style={{ fontSize: 22 }}>
                  Key Epistemic &amp; Clinical Takeaways
                </h2>
                <p className="chart-subtitle" style={{ marginBottom: 0 }}>
                  High-signal findings across every analytical dimension. Open Novice, Intermediate, or Expert above for full multi-paragraph narratives.
                </p>
              </div>
              <div className="takeaways-grid">
                {hub.key_takeaways.map((kt, idx) => (
                  <article key={kt.dimension_id} className="takeaway-card">
                    <div className="takeaway-card-head">
                      <span className="module-kicker" style={{ margin: 0 }}>
                        {String(idx + 1).padStart(2, '0')}
                      </span>
                      <h4>{kt.title}</h4>
                    </div>
                    <div className="takeaway-body">
                      <RichMarkdown text={kt.takeaway} onCiteClick={onCiteClick} />
                    </div>
                    {kt.citations.length > 0 && (
                      <div className="meta-row" style={{ marginTop: 8 }}>
                        {kt.citations.map((cid) => (
                          <CiteChip key={cid} paperId={cid} onCiteClick={onCiteClick} />
                        ))}
                      </div>
                    )}
                  </article>
                ))}
              </div>
            </section>
          )}

          {/* Module 5: Interdisciplinary Interface Perspectives */}
          {hub.discipline_perspectives.length > 0 && (
            <section className="chart-panel">
              <div className="kv-label">Interdisciplinary Interfaces</div>
              <h2 className="chart-title" style={{ fontSize: 22 }}>
                How Research Disciplines Frame {diagnosis.short_name}
              </h2>
              <p className="chart-subtitle">
                Comparing primary models, preferred methods, and structural blind spots across broad approaches and granular traditions.
              </p>
              <div className="perspective-grid" style={{ marginTop: 10 }}>
                {hub.discipline_perspectives.map((dp, idx) => {
                  const dm = getDisciplineMeta(dp.discipline);
                  const appKey = getApproachForDiscipline(dp.discipline);
                  const appMeta = APPROACH_META[appKey];
                  return (
                    <div key={`${dp.discipline}-${idx}`} className="perspective-card">
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 6, marginBottom: 4 }}>
                        <h4 style={{ margin: 0 }}>
                          <span
                            className="legend-dot"
                            style={{ background: dm.color, marginRight: 7 }}
                          />
                          {dm.label}
                        </h4>
                        <span className="tag" style={{ fontSize: 10, color: appMeta.color, flexShrink: 0 }}>
                          {appMeta.short}
                        </span>
                      </div>
                      <div>
                        <strong style={{ fontSize: 12 }}>Framing:</strong>{' '}
                        <RichMarkdown text={dp.framing} onCiteClick={onCiteClick} />
                      </div>
                      <p>
                        <strong>Methods:</strong> {dp.primary_methods}
                      </p>
                      <div>
                        <strong style={{ fontSize: 12 }}>Blind spots:</strong>{' '}
                        <RichMarkdown text={dp.blind_spots} onCiteClick={onCiteClick} />
                      </div>
                      {dp.key_citations.length > 0 && (
                        <div className="meta-row" style={{ marginTop: 6 }}>
                          {dp.key_citations.slice(0, 4).map((cid) => (
                            <CiteChip key={cid} paperId={cid} onCiteClick={onCiteClick} />
                          ))}
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            </section>
          )}

          {/* Module 6: Mainstream vs. Heterodox vs. Fringe Theories */}
          {hub.theory_comparisons.length > 0 && (
            <section className="chart-panel">
              <div className="kv-label">Epistemic Spectrum</div>
              <h2 className="chart-title" style={{ fontSize: 22 }}>
                Mainstream vs. Heterodox vs. Fringe Accounts
              </h2>
              <p className="chart-subtitle">
                Explicitly weighing consensus paradigms, active minority critiques, and speculative or discredited hypotheses.
              </p>
              <div style={{ overflowX: 'auto' }}>
                <table className="data-table">
                  <thead>
                    <tr>
                      <th>Theory / Model</th>
                      <th>Epistemic Tier</th>
                      <th>Core Claim</th>
                      <th>Evidence Status</th>
                      <th>Mainstream Response</th>
                    </tr>
                  </thead>
                  <tbody>
                    {hub.theory_comparisons.map((tc, i) => {
                      const tier = EPISTEMIC_TIER_META[tc.tier];
                      return (
                        <tr key={i} style={{ cursor: 'default' }}>
                          <td style={{ fontWeight: 600, minWidth: 160 }}>{tc.theory_name}</td>
                          <td>
                            <span className="tag" style={{ color: tier?.color, whiteSpace: 'nowrap' }}>
                              {tier?.label || tc.tier}
                            </span>
                          </td>
                          <td style={{ fontSize: 12.5 }}>
                            <RichMarkdown text={tc.core_claim} onCiteClick={onCiteClick} />
                          </td>
                          <td style={{ fontSize: 12.5, color: 'var(--ink-secondary)' }}>
                            <RichMarkdown text={tc.evidence_status} onCiteClick={onCiteClick} />
                          </td>
                          <td style={{ fontSize: 12.5, color: 'var(--ink-secondary)' }}>
                            <RichMarkdown text={tc.mainstream_response} onCiteClick={onCiteClick} />
                          </td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>
            </section>
          )}
        </>
      ) : hasPreliminaryData ? (
        /* Case B: Wave 0 Preliminary Corpus Available (Bibliography + Data Analysis already live!) */
        <section className="unresearched-hero">
          <div className="meta-row" style={{ marginBottom: 8 }}>
            <span className="tag tag-core">Wave 0 Preliminary Corpus Live</span>
            <span className="tag tag-mono">{manifest.paper_count} Verified Sources Indexed</span>
            {manifest.full_text_count > 0 && (
              <span className="tag">{manifest.full_text_count} Full-Text OA</span>
            )}
          </div>
          <h2 style={{ fontFamily: 'var(--serif)', fontSize: 24, margin: '4px 0 8px' }}>
            Literature Bibliography &amp; Preliminary Data Analysis Ready
          </h2>
          <p style={{ color: 'var(--ink-secondary)', maxWidth: 740, lineHeight: 1.6, margin: '0 0 18px' }}>
            Stratified discovery across OpenAlex, NCBI PubMed/PMC, and Stanford Encyclopedia of Philosophy has already
            populated the standalone <strong>Bibliography</strong> and <strong>Preliminary Data Analysis</strong> pages
            for <strong>{diagnosis.name}</strong>. Executive Hub narrative synthesis and on-demand reading-level pages
            have not yet been generated.
          </p>

          <div className="companion-docs-strip" style={{ marginBottom: 18 }}>
            <button
              type="button"
              className="companion-doc-card"
              onClick={() => onNavigatePage('bibliography')}
            >
              <BookMarked size={18} style={{ color: 'var(--accent)' }} />
              <div style={{ flex: 1, textAlign: 'left' }}>
                <strong>Browse Bibliography ({manifest.paper_count} papers)</strong>
                <span>Inspect abstracts, DOIs, disciplinary breakdown &amp; export BibTeX</span>
              </div>
              <ArrowRight size={15} />
            </button>
            <button
              type="button"
              className="companion-doc-card"
              onClick={() => onNavigatePage('analysis')}
            >
              <BarChart3 size={18} style={{ color: 'var(--psycho)' }} />
              <div style={{ flex: 1, textAlign: 'left' }}>
                <strong>Explore Preliminary Data Analysis</strong>
                <span>Publication timeline, citation matrix, WEIRD geography &amp; study designs</span>
              </div>
              <ArrowRight size={15} />
            </button>
          </div>

          {!staticOnly && (
            <button
              type="button"
              className="btn btn-primary"
              onClick={() => onRequestResearch(diagnosis, true)}
            >
              <Sparkles size={15} /> Synthesize Executive Hub &amp; Audit
            </button>
          )}
        </section>
      ) : (
        /* Case C: Unresearched Node */
        <section className="unresearched-hero">
          <h2 style={{ fontFamily: 'var(--serif)', fontSize: 24, margin: '0 0 8px' }}>
            No Research Dossier Yet for {diagnosis.name}
          </h2>
          <p style={{ color: 'var(--ink-secondary)', maxWidth: 720, lineHeight: 1.6, margin: 0 }}>
            Launch the autonomous multi-agent pipeline to create the separate <strong>Main Executive Hub</strong>,{' '}
            <strong>Bibliography</strong>, <strong>Data Analysis</strong>, and <strong>Epistemic Audit</strong> pages.
            Novice, Intermediate, and Expert reading-level pages can then be generated on demand.
          </p>
          <div className="agent-flow-list">
            <div className="agent-step-box">
              <strong>Agent 2 · Discovery</strong>
              6-track search across OpenAlex, NCBI PubMed/PMC, and SEP.
            </div>
            <div className="agent-step-box">
              <strong>Agent 3 · Extraction</strong>
              Structured findings, BPS weights, theories &amp; verbatim quotes.
            </div>
            <div className="agent-step-box">
              <strong>Agent 5 · Data Analysis</strong>
              Empirical cross-discipline citation matrix, timeline &amp; WEIRD bias.
            </div>
            <div className="agent-step-box">
              <strong>Agent 4 · Executive Hub</strong>
              Concise overview, 11 takeaways, 7-discipline interfaces &amp; fringe table.
            </div>
            <div className="agent-step-box">
              <strong>Agent 6 · Audit</strong>
              100% citation verification, claim spot-checks &amp; auto-repair.
            </div>
          </div>
          {!staticOnly ? (
            <button
              type="button"
              className="btn btn-primary"
              onClick={() => onRequestResearch(diagnosis, false)}
            >
              <Sparkles size={15} /> Research {diagnosis.short_name} Now
            </button>
          ) : (
            <div className="alert-banner" style={{ margin: 0 }}>
              This condition has not been researched in the static edition yet. Run <code>./run.sh</code> locally and{' '}
              <button
                type="button"
                className="cite-btn"
                style={{ fontFamily: 'var(--sans)', fontSize: 12, padding: '2px 7px' }}
                onClick={onOpenBackendModal}
              >
                connect your live backend
              </button>{' '}
              to research any diagnosis on demand.
            </div>
          )}
        </section>
      )}

      {/* Top Comorbidities & Nosology Connections (Always visible on Main Hub!) */}
      <section className="chart-panel">
        <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 4 }}>
          <Network size={17} style={{ color: 'var(--accent)' }} />
          <h2 className="chart-title" style={{ margin: 0, fontSize: 20 }}>
            Comorbidities &amp; Nosological Connections ({edges.length})
          </h2>
        </div>
        <p className="chart-subtitle">
          Click any connected diagnosis to jump directly to its Executive Hub page.
        </p>
        <div style={{ overflowX: 'auto' }}>
          <table className="data-table">
            <thead>
              <tr>
                <th>Connected Diagnosis</th>
                <th>Relationship</th>
                <th>Likelihood / Effect</th>
                <th>Evidence Source</th>
                <th>Clinical &amp; Conceptual Notes</th>
              </tr>
            </thead>
            <tbody>
              {edges.slice(0, 14).map((edge) => {
                const otherId = edge.source_id === diagnosis.id ? edge.target_id : edge.source_id;
                const other = diagnosisLookup.get(otherId);
                return (
                  <tr key={edge.id} onClick={() => onOpenDiagnosis(otherId)}>
                    <td style={{ fontWeight: 600 }}>
                      {other?.name || otherId}
                      {other?.research_status === 'researched' && (
                        <span className="tag tag-researched" style={{ marginLeft: 8 }}>
                          Hub Ready
                        </span>
                      )}
                    </td>
                    <td>
                      <span className="tag">{RELATIONSHIP_LABELS[edge.relationship_type]}</span>
                    </td>
                    <td style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>
                      {edge.odds_ratio != null ? `OR ${edge.odds_ratio}` : ''}
                      {edge.odds_ratio != null && edge.co_occurrence_pct != null ? ' · ' : ''}
                      {edge.co_occurrence_pct != null ? `${edge.co_occurrence_pct}%` : ''}
                      {edge.odds_ratio == null && edge.co_occurrence_pct == null
                        ? `${Math.round(edge.likelihood_score * 100)}%`
                        : ''}
                    </td>
                    <td>
                      {edge.evidence_source === 'literature_verified' ? (
                        <span className="tag tag-researched">Literature Verified</span>
                      ) : (
                        <span className="tag">Baseline Nosology</span>
                      )}
                    </td>
                    <td style={{ fontSize: 12.5, color: 'var(--ink-secondary)' }}>{edge.description}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
