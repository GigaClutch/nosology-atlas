import { useState } from 'react';
import type { AuditScorecard, ScopedAuditRecord } from '../types';
import { getDisciplineMeta } from '../utils/format';
import { MetricInfo } from './MetricInfo';

export function ScopedAuditPanel({
  scoped,
  onInspectPaper,
}: {
  scoped: ScopedAuditRecord;
  onInspectPaper?: (paperId: string) => void;
}) {
  const scopes: { key: string; label: string; audit: AuditScorecard }[] = [];
  if (scoped.base) {
    scopes.push({ key: 'base', label: 'Base Executive Hub', audit: scoped.base });
  }
  for (const t of ['novice', 'intermediate', 'expert'] as const) {
    if (scoped.tiers?.[t]) {
      scopes.push({
        key: t,
        label: `${t[0].toUpperCase() + t.slice(1)} Tier`,
        audit: scoped.tiers[t],
      });
    }
  }
  const [selectedScope, setSelectedScope] = useState<string>(scopes[0]?.key || 'base');
  const active = scopes.find((s) => s.key === selectedScope) || scopes[0];
  if (!active) {
    return (
      <div className="unresearched-hero">
        <p style={{ margin: 0, color: 'var(--muted)' }}>No audit scorecard recorded yet for this diagnosis.</p>
      </div>
    );
  }
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
      {scopes.length > 1 && (
        <div className="segmented" role="tablist" aria-label="Audit scope">
          {scopes.map((sc) => (
            <button
              key={sc.key}
              type="button"
              role="tab"
              aria-selected={active.key === sc.key}
              className={active.key === sc.key ? 'active' : ''}
              onClick={() => setSelectedScope(sc.key)}
            >
              {sc.label} ({sc.audit.grade} · {sc.audit.overall_score.toFixed(0)})
            </button>
          ))}
        </div>
      )}
      <AuditPanel
        audit={active.audit}
        scopeKey={active.key}
        generatedTierCount={Object.keys(scoped.tiers || {}).length}
        onInspectPaper={onInspectPaper}
      />
    </div>
  );
}

interface AuditPanelProps {
  audit: AuditScorecard;
  scopeKey?: string;
  generatedTierCount?: number;
  onInspectPaper?: (paperId: string) => void;
}

export function AuditPanel({
  audit,
  scopeKey = 'base',
  generatedTierCount = 0,
  onInspectPaper,
}: AuditPanelProps) {
  const m = audit.mechanical;
  const e = audit.epistemic;
  const tierStatusLabel =
    scopeKey !== 'base'
      ? m.all_tiers_present
        ? 'Tier Depth Gate Passed'
        : 'Tier depth gap detected'
      : generatedTierCount >= 3 && m.all_tiers_present
        ? 'All 3 Reader Tiers Audited'
        : `Reader Tiers On-Demand (${generatedTierCount}/3 audited)`;

  const verdictColor = (v: string) => {
    if (v === 'supported') return 'var(--grade-a)';
    if (v === 'partially_supported') return 'var(--grade-b)';
    if (v === 'overstated') return 'var(--grade-c)';
    return 'var(--grade-d)';
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 20 }}>
      {/* Top Summary Banner */}
      <section className="chart-panel" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 18 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
          <div
            className={`audit-grade grade-${audit.grade}`}
            style={{ width: 62, height: 62, fontSize: 28, borderRadius: 12 }}
          >
            {audit.grade}
          </div>
          <div>
            <div className="kv-label">Agent 6 Independent Epistemic &amp; Mechanical Audit</div>
            <h3 className="chart-title" style={{ fontSize: 24, marginBottom: 4, display: 'inline-flex', alignItems: 'center', gap: 8 }}>
              Overall Trust Score: {audit.overall_score.toFixed(1)} / 100
              <MetricInfo
                metricId="audit_trust_score"
                liveContextTitle="Audit Scorecard Breakdown"
                liveRows={[
                  { label: 'Overall Score & Grade', value: `${audit.overall_score.toFixed(1)} / 100 (Grade ${audit.grade})` },
                  { label: 'Citation Validity', value: `${m.citations_valid}/${m.citations_total} (${Math.round(m.citation_pass_rate * 100)}%)` },
                  { label: 'Verbatim Quote Match', value: `${m.quotes_verified}/${m.quotes_total} (${Math.round(m.quote_pass_rate * 100)}%)` },
                  { label: 'Disciplinary Balance', value: `${Math.round(e.disciplinary_balance_score)} / 100` },
                  { label: 'Mainstream vs. Fringe Fairness', value: `${Math.round(e.fringe_fairness_score)} / 100` },
                ]}
              />
            </h3>
            <div style={{ fontSize: 12.5, color: 'var(--muted)' }}>
              Audited {new Date(audit.audited_at).toLocaleString()} · Run Cost:{' '}
              <strong style={{ color: 'var(--ink)' }}>${audit.total_cost_usd.toFixed(4)}</strong>
              {audit.auto_repaired && (
                <span className="tag tag-researched" style={{ marginLeft: 10 }}>
                  Auto-repaired after initial audit check
                </span>
              )}
            </div>
          </div>
        </div>
      </section>

      {/* Mechanical vs Epistemic Scorecard Grid */}
      <div className="charts-grid">
        <section className="chart-panel">
          <h3 className="chart-title">Layer 1: Mechanical Integrity Gates</h3>
          <p className="chart-subtitle">100% deterministic programmatic checks over citations, quotes, and structure.</p>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 13 }}>
                <span style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
                  Verified Citations <MetricInfo metricId="citation_pass_rate" size={12} />
                </span>
                <strong style={{ fontFamily: 'var(--mono)' }}>
                  {m.citations_valid} / {m.citations_total} ({Math.round(m.citation_pass_rate * 100)}%)
                </strong>
              </div>
              <div className="meter-track" style={{ marginTop: 5 }}>
                <div className="meter-fill" style={{ width: `${m.citation_pass_rate * 100}%`, background: 'var(--grade-a)' }} />
              </div>
            </div>
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 13 }}>
                <span style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
                  Verbatim Quotes Matched in Source Text <MetricInfo metricId="quote_verification" size={12} />
                </span>
                <strong style={{ fontFamily: 'var(--mono)' }}>
                  {m.quotes_verified} / {m.quotes_total} ({Math.round(m.quote_pass_rate * 100)}%)
                </strong>
              </div>
              <div className="meter-track" style={{ marginTop: 5 }}>
                <div className="meter-fill" style={{ width: `${m.quote_pass_rate * 100}%`, background: 'var(--grade-b)' }} />
              </div>
            </div>
            <div>
              {(() => {
                const totalDiscs = Math.max(
                  1,
                  m.disciplinary_coverage_count + m.missing_disciplines.length
                );
                return (
                  <>
                    <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 13 }}>
                      <span>Disciplinary Coverage (≥2 works)</span>
                      <strong style={{ fontFamily: 'var(--mono)' }}>
                        {m.disciplinary_coverage_count} / {totalDiscs} fields
                      </strong>
                    </div>
                    <div className="meter-track" style={{ marginTop: 5 }}>
                      <div
                        className="meter-fill"
                        style={{ width: `${Math.min(100, (m.disciplinary_coverage_count / totalDiscs) * 100)}%` }}
                      />
                    </div>
                  </>
                );
              })()}
            </div>
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 13 }}>
                <span>Open-Access Full-Text Extraction Share</span>
                <strong style={{ fontFamily: 'var(--mono)' }}>{Math.round(m.full_text_ratio * 100)}%</strong>
              </div>
              <div className="meter-track" style={{ marginTop: 5 }}>
                <div className="meter-fill" style={{ width: `${m.full_text_ratio * 100}%`, background: 'var(--psycho)' }} />
              </div>
            </div>
            <div className="meta-row" style={{ marginTop: 4 }}>
              <span className="tag">{m.all_modules_present ? '11/11 Modules Complete' : `Missing: ${m.missing_modules.join(', ')}`}</span>
              <span className="tag">{tierStatusLabel}</span>
            </div>
          </div>
        </section>

        <section className="chart-panel">
          <h3 className="chart-title">Layer 2: Independent Epistemic Evaluation</h3>
          <p className="chart-subtitle">Skeptical verifier pass auditing balance, fringe treatment, and tier consistency.</p>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
            {[
              { label: 'Disciplinary Balance', metricId: 'disciplinary_balance' as const, score: e.disciplinary_balance_score, note: e.disciplinary_balance_note },
              { label: 'Mainstream vs. Fringe Fairness', metricId: 'fringe_fairness' as const, score: e.fringe_fairness_score, note: e.fringe_fairness_note },
              { label: 'Analytical & Tier Consistency', metricId: null, score: e.tier_consistency_score, note: e.tier_consistency_note },
            ].map((item) => (
              <div key={item.label}>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 13, fontWeight: 600 }}>
                  <span style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
                    {item.label}
                    {item.metricId && <MetricInfo metricId={item.metricId} size={12} />}
                  </span>
                  <span style={{ fontFamily: 'var(--mono)' }}>{Math.round(item.score)} / 100</span>
                </div>
                <div className="meter-track" style={{ margin: '5px 0' }}>
                  <div className="meter-fill" style={{ width: `${item.score}%` }} />
                </div>
                <div style={{ fontSize: 12, color: 'var(--muted)', lineHeight: 1.45 }}>{item.note}</div>
              </div>
            ))}
          </div>
        </section>
      </div>

      {/* Claim Spot-Checks */}
      {e.claim_spot_checks.length > 0 && (
        <section className="chart-panel">
          <h3 className="chart-title">Independent Claim-to-Source Spot Checks</h3>
          <p className="chart-subtitle">
            Specific report claims audited directly against the cited paper’s extracted findings and verified excerpts.
          </p>
          <table className="data-table">
            <thead>
              <tr>
                <th>Module</th>
                <th>Claim Checked</th>
                <th>Cited Paper</th>
                <th>Verdict</th>
                <th>Auditor Note</th>
              </tr>
            </thead>
            <tbody>
              {e.claim_spot_checks.map((sc, i) => (
                <tr key={i} style={{ cursor: 'default' }}>
                  <td style={{ fontSize: 12, color: 'var(--muted)' }}>{sc.module_id.replace(/_/g, ' ')}</td>
                  <td style={{ fontSize: 13 }}>{sc.claim}</td>
                  <td>
                    <button
                      type="button"
                      className="cite-btn"
                      onClick={() => onInspectPaper?.(sc.cited_paper_id)}
                    >
                      {sc.cited_paper_id}
                    </button>
                  </td>
                  <td>
                    <span
                      className="tag"
                      style={{ color: verdictColor(sc.verdict), fontWeight: 700, whiteSpace: 'nowrap' }}
                    >
                      {sc.verdict.replace(/_/g, ' ')}
                    </span>
                  </td>
                  <td style={{ fontSize: 12.5, color: 'var(--ink-secondary)' }}>{sc.note}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>
      )}

      {/* Caveats, Limitations & Provenance */}
      <div className="charts-grid">
        <section className="chart-panel">
          <h3 className="chart-title">Flagged Caveats &amp; Limitations</h3>
          {audit.flagged_caveats.length > 0 && (
            <>
              <div className="kv-label" style={{ marginTop: 8 }}>Caveats</div>
              <ul style={{ margin: '4px 0 12px 18px', fontSize: 13, color: 'var(--ink-secondary)' }}>
                {audit.flagged_caveats.map((c, i) => (
                  <li key={i} style={{ marginBottom: 4 }}>{c}</li>
                ))}
              </ul>
            </>
          )}
          <div className="kv-label">Known Corpus Limitations</div>
          <ul style={{ margin: '4px 0 0 18px', fontSize: 13, color: 'var(--ink-secondary)' }}>
            {audit.limitations.length > 0 ? (
              audit.limitations.map((l, i) => (
                <li key={i} style={{ marginBottom: 4 }}>{l}</li>
              ))
            ) : (
              <li>No major structural corpus gaps flagged.</li>
            )}
          </ul>
          {m.missing_disciplines.length > 0 && (
            <div style={{ marginTop: 10, fontSize: 12, color: 'var(--muted)' }}>
              Sparse coverage: {m.missing_disciplines.map((d) => getDisciplineMeta(d).label).join(', ')}
            </div>
          )}
        </section>

        <section className="chart-panel">
          <h3 className="chart-title">Cost &amp; Model Provenance</h3>
          <p className="chart-subtitle">Transparent breakdown of API spend and model routing per agent stage.</p>
          <table className="data-table">
            <thead>
              <tr>
                <th>Stage</th>
                <th>Model</th>
                <th style={{ textAlign: 'right' }}>Cost (USD)</th>
              </tr>
            </thead>
            <tbody>
              {Object.entries(audit.models_used).map(([stage, model]) => (
                <tr key={stage} style={{ cursor: 'default' }}>
                  <td style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>{stage}</td>
                  <td style={{ fontFamily: 'var(--mono)', fontSize: 12, color: 'var(--muted)' }}>{model}</td>
                  <td style={{ fontFamily: 'var(--mono)', fontSize: 12, textAlign: 'right' }}>
                    ${(audit.stage_costs[stage] ?? 0).toFixed(4)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>
      </div>
    </div>
  );
}
