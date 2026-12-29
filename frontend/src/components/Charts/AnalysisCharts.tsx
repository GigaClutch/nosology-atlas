import { useState } from 'react';
import type { AnalysisArtifact, ComorbidityEdge, DiagnosisNode, EpistemicTier } from '../../types';
import {
  APPROACH_META,
  EPISTEMIC_TIER_META,
  formatStudyDesign,
  getApproachForDiscipline,
  getTaxonomyMeta,
} from '../../utils/format';
import { MetricInfo } from '../MetricInfo';

interface AnalysisChartsProps {
  analysis: AnalysisArtifact;
  edges: ComorbidityEdge[];
  diagnosisLookup: Map<string, DiagnosisNode>;
  currentId: string;
  preliminary?: boolean;
}

export function AnalysisCharts({
  analysis,
  edges,
  diagnosisLookup,
  currentId,
  preliminary = false,
}: AnalysisChartsProps) {
  const [hoveredCell, setHoveredCell] = useState<{
    src: string;
    tgt: string;
    share: number;
    count: number;
  } | null>(null);
  const [matrixLevel, setMatrixLevel] = useState<'approach' | 'discipline'>(
    analysis.approach_matrix ? 'approach' : 'discipline'
  );
  const [bpsLevel, setBpsLevel] = useState<'approach' | 'discipline'>(
    analysis.bps_by_approach && Object.keys(analysis.bps_by_approach).length > 0 ? 'approach' : 'discipline'
  );

  const hasApproachMatrix = Boolean(analysis.approach_matrix);
  const effectiveMatrixLevel: 'approach' | 'discipline' =
    matrixLevel === 'approach' && hasApproachMatrix ? 'approach' : 'discipline';
  const cm =
    effectiveMatrixLevel === 'approach' && analysis.approach_matrix
      ? analysis.approach_matrix
      : analysis.citation_matrix;
  const isCompactMatrix = effectiveMatrixLevel === 'discipline' && cm.disciplines.length > 8;

  const hasApproachBps = Boolean(analysis.bps_by_approach && Object.keys(analysis.bps_by_approach).length > 0);
  const effectiveBpsLevel: 'approach' | 'discipline' =
    bpsLevel === 'approach' && hasApproachBps ? 'approach' : 'discipline';
  const bpsEntries = Object.entries(
    effectiveBpsLevel === 'approach' && analysis.bps_by_approach
      ? analysis.bps_by_approach
      : analysis.bps_by_discipline
  );

  const rd = analysis.research_depth;
  const totalDiscCount = Object.keys(analysis.discipline_counts || {}).length || 17;
  const maxTimeline = Math.max(1, ...analysis.publication_timeline.map((d) => d.total));
  const evidenceEntries = Object.entries(analysis.evidence_pyramid).sort((a, b) => b[1] - a[1]);
  const maxEvidence = Math.max(1, ...evidenceEntries.map(([, c]) => c));
  const regionEntries = Object.entries(analysis.weird_analysis.by_region || {});
  const maxRegion = Math.max(1, ...regionEntries.map(([, c]) => c));
  const eraEntries = Object.entries(analysis.bps_by_era || {});
  const epistemicEntries = Object.entries(analysis.epistemic_distribution || {}).filter(([, c]) => c > 0);
  const maxEpistemic = Math.max(1, ...epistemicEntries.map(([, c]) => c));
  const framingDiv = analysis.corpus_stats.bps_framing_divergence ?? 0;

  const comorbEdges = edges
    .filter((e) => e.relationship_type === 'COMORBID_WITH' || e.odds_ratio != null || e.co_occurrence_pct != null)
    .slice(0, 10);

  return (
    <div className="charts-grid">
      {preliminary && (
        <div className="alert-banner warn full-span" style={{ margin: 0 }}>
          <strong>Preliminary Bibliometric Analysis:</strong> Computed directly from OpenAlex, NCBI PubMed/PMC,
          and Stanford Encyclopedia of Philosophy metadata ({analysis.corpus_stats.total_papers} surveyed papers).
          Biopsychosocial weights, epistemic tier classifications, and full narrative synthesis become available once
          deep paper extraction and Executive Hub synthesis run for this condition.
        </div>
      )}

      {/* 0. Research Depth Score 6-Component Transparency Panel */}
      {rd && (
        <section className="chart-panel full-span">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 16, flexWrap: 'wrap', marginBottom: 12 }}>
            <div>
              <h3 className="chart-title" style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
                Research Depth Score Breakdown
                <MetricInfo
                  metricId="research_depth_score"
                  liveContextTitle="Component Score Calculation (This Condition)"
                  liveRows={[
                    { label: 'Corpus Scale (/30)', value: `${rd.corpus_scale_pts.toFixed(1)} / 30`, detail: `${rd.papers_scanned} verified articles surveyed` },
                    { label: 'Deep Evidence Extraction (/20)', value: `${rd.deep_extraction_pts.toFixed(1)} / 20`, detail: `${rd.papers_deep_extracted} core papers deeply extracted` },
                    { label: 'OA Full-Text Depth (/15)', value: `${rd.full_text_pts.toFixed(1)} / 15`, detail: `${rd.full_text_count} open-access full texts cached` },
                    { label: 'Disciplinary Breadth (/15)', value: `${rd.disciplinary_breadth_pts.toFixed(1)} / 15`, detail: `${rd.disciplines_well_covered}/${totalDiscCount} fields ≥5 works (${rd.disciplines_covered}/${totalDiscCount} covered)` },
                    { label: 'Citation Graph Density (/10)', value: `${rd.citation_graph_pts.toFixed(1)} / 10`, detail: `${rd.resolved_reference_edges.toLocaleString()} resolved citation edges` },
                    { label: 'Longitudinal & Audit Rigor (/10)', value: `${rd.context_audit_pts.toFixed(1)} / 10`, detail: `${rd.has_global_timeline ? 'Timeline ✓' : 'Timeline —'} · ${rd.is_audited ? 'Audited ✓' : 'Audit pending'}` },
                  ]}
                />
              </h3>
              <p className="chart-subtitle" style={{ marginBottom: 0 }}>
                Quantifies how thoroughly this condition has been surveyed across literature volume, deep extraction,
                full-text OA access, 4-approach × {totalDiscCount}-discipline breadth, empirical citation links, and independent auditing.
              </p>
            </div>
            <div style={{ textAlign: 'right', display: 'flex', alignItems: 'center', gap: 12 }}>
              <span className={`depth-pill depth-${rd.tier.toLowerCase()}`} style={{ fontSize: 12.5, padding: '4px 10px' }}>
                {rd.tier}
              </span>
              <div style={{ fontFamily: 'var(--serif)', fontSize: 28, fontWeight: 600 }}>
                {rd.score.toFixed(1)}
                <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
              </div>
            </div>
          </div>

          <div className="depth-components-grid">
            {[
              { label: 'Corpus Scale', pts: rd.corpus_scale_pts, max: 30, note: `${rd.papers_scanned} surveyed works` },
              { label: 'Deep Extraction', pts: rd.deep_extraction_pts, max: 20, note: `${rd.papers_deep_extracted} core extracted` },
              { label: 'OA Full-Text Depth', pts: rd.full_text_pts, max: 15, note: `${rd.full_text_count} full-text articles` },
              { label: 'Approach & Field Breadth', pts: rd.disciplinary_breadth_pts, max: 15, note: `${rd.disciplines_well_covered}/${totalDiscCount} fields ≥5 works` },
              { label: 'Citation Graph Density', pts: rd.citation_graph_pts, max: 10, note: `${rd.resolved_reference_edges.toLocaleString()} resolved links` },
              { label: 'Timeline & Audit', pts: rd.context_audit_pts, max: 10, note: `${rd.has_global_timeline ? 'Timeline' : 'No timeline'} · ${rd.is_audited ? 'Audited' : 'Unaudited'}` },
            ].map((c) => (
              <div key={c.label} className="depth-comp-card">
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12, marginBottom: 4 }}>
                  <span style={{ fontWeight: 600 }}>{c.label}</span>
                  <span style={{ fontFamily: 'var(--mono)', fontSize: 11.5, color: 'var(--accent)' }}>
                    {c.pts.toFixed(1)} / {c.max}
                  </span>
                </div>
                <div className="meter-track" style={{ height: 6, marginBottom: 4 }}>
                  <div className="meter-fill" style={{ width: `${Math.min(100, (c.pts / c.max) * 100)}%` }} />
                </div>
                <div style={{ fontSize: 11, color: 'var(--muted)' }}>{c.note}</div>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* 1. Interdisciplinary Citation Matrix */}
      <section className="chart-panel full-span">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 16, flexWrap: 'wrap' }}>
          <div>
            <h3 className="chart-title" style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
              {effectiveMatrixLevel === 'approach'
                ? 'Cross-Approach Citation Matrix (4×4)'
                : `Granular Cross-Discipline Citation Matrix (${cm.disciplines.length}×${cm.disciplines.length})`}
              <MetricInfo
                metricId="citation_matrix"
                liveContextTitle="Citation Matrix Summary"
                liveRows={[
                  { label: 'Resolved Reference Links', value: cm.resolved_reference_edges.toLocaleString() },
                  { label: 'Active Cohesion Score', value: `${cm.cross_discipline_index.toFixed(1)} / 100` },
                  { label: 'Self-Citation Silo Rate', value: `${(100 - cm.cross_discipline_index).toFixed(1)}%` },
                  {
                    label: 'Isolated Fields (≥72% self-cite)',
                    value:
                      cm.isolated_disciplines.length > 0
                        ? cm.isolated_disciplines.map((d) => getTaxonomyMeta(d, effectiveMatrixLevel).short).join(', ')
                        : 'None',
                  },
                ]}
              />
            </h3>
            <p className="chart-subtitle">
              Row = citing {effectiveMatrixLevel}; Column = cited {effectiveMatrixLevel}. Diagonal cells reveal silos
              (self-citation); off-diagonal heat reveals cross-paradigm dialogue. ({cm.resolved_reference_edges.toLocaleString()} resolved citation links)
            </p>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 14, flexWrap: 'wrap' }}>
            {hasApproachMatrix && (
              <div className="segmented" role="tablist" aria-label="Condition matrix granularity">
                <button
                  type="button"
                  role="tab"
                  aria-selected={effectiveMatrixLevel === 'approach'}
                  className={effectiveMatrixLevel === 'approach' ? 'active' : ''}
                  onClick={() => {
                    setMatrixLevel('approach');
                    setHoveredCell(null);
                  }}
                >
                  4 Approaches
                </button>
                <button
                  type="button"
                  role="tab"
                  aria-selected={effectiveMatrixLevel === 'discipline'}
                  className={effectiveMatrixLevel === 'discipline' ? 'active' : ''}
                  onClick={() => {
                    setMatrixLevel('discipline');
                    setHoveredCell(null);
                  }}
                >
                  {analysis.citation_matrix.disciplines.length} Disciplines
                </button>
              </div>
            )}
            <div style={{ textAlign: 'right' }}>
              <div className="kv-label" style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
                {effectiveMatrixLevel === 'approach' ? 'Approach Cohesion' : 'Discipline Cohesion'}
                <MetricInfo metricId="interdisciplinary_cohesion" size={13} />
              </div>
              <div style={{ fontFamily: 'var(--serif)', fontSize: 28, fontWeight: 600 }}>
                {cm.cross_discipline_index.toFixed(1)}
                <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
              </div>
            </div>
          </div>
        </div>

        <div style={{ overflowX: 'auto', marginTop: 8 }}>
          <table
            style={{
              width: '100%',
              borderCollapse: 'separate',
              borderSpacing: isCompactMatrix ? 2 : 4,
              fontSize: isCompactMatrix ? 10.5 : 12,
            }}
          >
            <thead>
              <tr>
                <th style={{ textAlign: 'left', color: 'var(--muted)', fontWeight: 600, padding: '4px 6px', whiteSpace: 'nowrap' }}>
                  Citing ↓ / Cited →
                </th>
                {cm.disciplines.map((d) => {
                  const meta = getTaxonomyMeta(d, effectiveMatrixLevel);
                  return (
                    <th
                      key={d}
                      title={meta.label}
                      style={{
                        textAlign: 'center',
                        color: 'var(--muted)',
                        fontWeight: 600,
                        padding: isCompactMatrix ? '4px 3px' : '4px 6px',
                        minWidth: isCompactMatrix ? 48 : 96,
                        fontSize: isCompactMatrix ? 10 : 12,
                      }}
                    >
                      {meta.short}
                    </th>
                  );
                })}
              </tr>
            </thead>
            <tbody>
              {cm.disciplines.map((srcDisc, i) => {
                const srcMeta = getTaxonomyMeta(srcDisc, effectiveMatrixLevel);
                const leftAccent =
                  effectiveMatrixLevel === 'discipline'
                    ? APPROACH_META[getApproachForDiscipline(srcDisc)].color
                    : srcMeta.color;
                return (
                  <tr key={srcDisc}>
                    <td
                      title={srcMeta.label}
                      style={{
                        fontWeight: 600,
                        padding: isCompactMatrix ? '4px 6px' : '7px 8px',
                        whiteSpace: 'nowrap',
                        borderLeft: isCompactMatrix ? `3px solid ${leftAccent}` : undefined,
                      }}
                    >
                      <span className="legend-dot" style={{ background: srcMeta.color, marginRight: 6 }} />
                      {effectiveMatrixLevel === 'approach' ? srcMeta.label : srcMeta.short}
                    </td>
                    {cm.disciplines.map((tgtDisc, j) => {
                      const share = cm.matrix[i]?.[j] ?? 0;
                      const count = cm.raw_counts[i]?.[j] ?? 0;
                      const isDiag = i === j;
                      const alpha = Math.min(0.88, share * 0.95);
                      const bg =
                        count === 0
                          ? 'var(--surface-subtle)'
                          : isDiag
                            ? `color-mix(in srgb, var(--social) ${Math.round(alpha * 100)}%, var(--surface))`
                            : `color-mix(in srgb, var(--accent) ${Math.round(alpha * 100)}%, var(--surface))`;
                      return (
                        <td
                          key={tgtDisc}
                          onMouseEnter={() => setHoveredCell({ src: srcDisc, tgt: tgtDisc, share, count })}
                          onMouseLeave={() => setHoveredCell(null)}
                          style={{
                            background: bg,
                            color: alpha > 0.52 ? '#ffffff' : 'var(--ink)',
                            textAlign: 'center',
                            padding: isCompactMatrix ? '5px 3px' : '10px 6px',
                            borderRadius: 4,
                            fontFamily: 'var(--mono)',
                            fontSize: isCompactMatrix ? 10 : 11.5,
                            border: isDiag ? '1px dashed var(--border-strong)' : '1px solid var(--border)',
                            cursor: 'default',
                          }}
                        >
                          {count > 0 ? `${Math.round(share * 100)}%` : '·'}
                        </td>
                      );
                    })}
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        <div
          style={{
            marginTop: 12,
            display: 'flex',
            justifyContent: 'space-between',
            flexWrap: 'wrap',
            gap: 10,
            fontSize: 12,
            color: 'var(--muted)',
          }}
        >
          <span>
            {hoveredCell
              ? `${getTaxonomyMeta(hoveredCell.src, effectiveMatrixLevel).label} → ${
                  getTaxonomyMeta(hoveredCell.tgt, effectiveMatrixLevel).label
                }: ${Math.round(hoveredCell.share * 100)}% (${hoveredCell.count} citation${hoveredCell.count === 1 ? '' : 's'})`
              : cm.note}
          </span>
          {cm.strongest_bridges.length > 0 && (
            <span>
              Strongest bridge:{' '}
              <strong style={{ color: 'var(--ink)' }}>
                {getTaxonomyMeta(cm.strongest_bridges[0].source_discipline, effectiveMatrixLevel).short} →{' '}
                {getTaxonomyMeta(cm.strongest_bridges[0].target_discipline, effectiveMatrixLevel).short} (
                {Math.round(cm.strongest_bridges[0].citation_share * 100)}%)
              </strong>
            </span>
          )}
        </div>
      </section>

      {/* 2. Publication Trajectory by Decade */}
      <section className="chart-panel">
        <h3 className="chart-title" style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
          Historical Research Volume by Decade
          <MetricInfo metricId="publication_timeline" />
        </h3>
        <p className="chart-subtitle">
          Global OpenAlex &amp; PubMed indexed publication output across decades, illustrating paradigm expansion over time.
        </p>
        <div style={{ display: 'flex', alignItems: 'flex-end', gap: 10, height: 190, paddingTop: 16 }}>
          {analysis.publication_timeline.map((pt) => {
            const pct = Math.max(4, Math.round((pt.total / maxTimeline) * 100));
            return (
              <div
                key={pt.decade}
                style={{
                  flex: 1,
                  display: 'flex',
                  flexDirection: 'column',
                  alignItems: 'center',
                  height: '100%',
                  justifyContent: 'flex-end',
                  gap: 6,
                }}
                title={`${pt.decade}: ${pt.total.toLocaleString()} indexed works`}
              >
                <span style={{ fontFamily: 'var(--mono)', fontSize: 10.5, color: 'var(--muted)' }}>
                  {pt.total >= 1000 ? `${(pt.total / 1000).toFixed(1)}k` : pt.total}
                </span>
                <div
                  style={{
                    width: '100%',
                    maxWidth: 44,
                    height: `${pct}%`,
                    background: 'var(--accent)',
                    borderRadius: '4px 4px 0 0',
                    transition: 'height 0.25s ease',
                  }}
                />
                <span style={{ fontSize: 11, color: 'var(--ink-secondary)', fontWeight: 500 }}>{pt.decade}</span>
              </div>
            );
          })}
        </div>
      </section>

      {/* 3. Biopsychosocial Divergence by Approach / Discipline */}
      <section className="chart-panel">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 10, flexWrap: 'wrap' }}>
          <div>
            <h3 className="chart-title" style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
              Biopsychosocial Framing by {effectiveBpsLevel === 'approach' ? 'Broad Approach' : 'Discipline'}
              <MetricInfo metricId="bps_by_discipline" />
            </h3>
            <p className="chart-subtitle">
              How heavily each {effectiveBpsLevel} emphasizes biological, psychological, vs. social/structural causal accounts.
            </p>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
            {hasApproachBps && (
              <div className="segmented" role="tablist" aria-label="BPS grouping">
                <button
                  type="button"
                  role="tab"
                  aria-selected={effectiveBpsLevel === 'approach'}
                  className={effectiveBpsLevel === 'approach' ? 'active' : ''}
                  onClick={() => setBpsLevel('approach')}
                >
                  4 Approaches
                </button>
                <button
                  type="button"
                  role="tab"
                  aria-selected={effectiveBpsLevel === 'discipline'}
                  className={effectiveBpsLevel === 'discipline' ? 'active' : ''}
                  onClick={() => setBpsLevel('discipline')}
                >
                  Granular
                </button>
              </div>
            )}
            {framingDiv > 0 && (
              <div style={{ textAlign: 'right', flexShrink: 0 }}>
                <div className="kv-label" style={{ display: 'inline-flex', alignItems: 'center', gap: 4 }}>
                  Divergence
                  <MetricInfo
                    metricId="bps_framing_divergence"
                    size={12}
                    liveRows={[
                      { label: 'BPS Framing Divergence', value: `${framingDiv.toFixed(1)} / 100` },
                      { label: 'Disciplines Compared', value: `${Object.keys(analysis.bps_by_discipline).length}` },
                    ]}
                  />
                </div>
                <div style={{ fontFamily: 'var(--mono)', fontSize: 14, fontWeight: 700, color: 'var(--social)' }}>
                  {framingDiv.toFixed(1)}/100
                </div>
              </div>
            )}
          </div>
        </div>
        <div style={{ display: 'flex', gap: 14, fontSize: 11.5, marginBottom: 12 }}>
          <span><span className="legend-dot" style={{ background: 'var(--bio)', marginRight: 5 }} />Biological</span>
          <span><span className="legend-dot" style={{ background: 'var(--psycho)', marginRight: 5 }} />Psychological</span>
          <span><span className="legend-dot" style={{ background: 'var(--social)', marginRight: 5 }} />Social / Structural</span>
        </div>
        {bpsEntries.length > 0 ? (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
            {bpsEntries.map(([key, bps]) => (
              <div key={key}>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12, marginBottom: 4 }}>
                  <span style={{ fontWeight: 500 }}>{getTaxonomyMeta(key, effectiveBpsLevel).label}</span>
                  <span style={{ fontFamily: 'var(--mono)', fontSize: 11, color: 'var(--muted)' }}>
                    {Math.round(bps.bio * 100)}% / {Math.round(bps.psycho * 100)}% / {Math.round(bps.social * 100)}%
                  </span>
                </div>
                <div className="meter-track" style={{ height: 10 }}>
                  <div style={{ width: `${bps.bio * 100}%`, background: 'var(--bio)' }} />
                  <div style={{ width: `${bps.psycho * 100}%`, background: 'var(--psycho)' }} />
                  <div style={{ width: `${bps.social * 100}%`, background: 'var(--social)' }} />
                </div>
              </div>
            ))}
          </div>
        ) : (
          <p style={{ fontSize: 12.5, color: 'var(--muted)', margin: 0 }}>
            Disciplinary BPS weighting is computed once Agent 3 paper extractions complete.
          </p>
        )}
      </section>

      {/* 4. Historical Biopsychosocial Framing Shift by Era */}
      {eraEntries.length > 0 && (
        <section className="chart-panel">
          <h3 className="chart-title" style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
            Historical Framing Shift by Era
            <MetricInfo metricId="bps_by_era" />
          </h3>
          <p className="chart-subtitle">
            Evolution of biological, psychological, and social emphasis across publication eras in the corpus.
          </p>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
            {eraEntries.map(([era, bps]) => (
              <div key={era}>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12, marginBottom: 4 }}>
                  <span style={{ fontWeight: 600 }}>{era}</span>
                  <span style={{ fontFamily: 'var(--mono)', fontSize: 11, color: 'var(--muted)' }}>
                    Bio {Math.round(bps.bio * 100)}% · Psy {Math.round(bps.psycho * 100)}% · Soc {Math.round(bps.social * 100)}%
                  </span>
                </div>
                <div className="meter-track" style={{ height: 10 }}>
                  <div style={{ width: `${bps.bio * 100}%`, background: 'var(--bio)' }} />
                  <div style={{ width: `${bps.psycho * 100}%`, background: 'var(--psycho)' }} />
                  <div style={{ width: `${bps.social * 100}%`, background: 'var(--social)' }} />
                </div>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* 5. Epistemic Consensus vs. Heterodox/Fringe Distribution */}
      {epistemicEntries.length > 0 && (
        <section className="chart-panel">
          <h3 className="chart-title" style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
            Epistemic Spectrum of Cataloged Literature
            <MetricInfo metricId="epistemic_spectrum" />
          </h3>
          <p className="chart-subtitle">
            Classification of deeply extracted papers across mainstream consensus, active debate, heterodox minority, and fringe/historical work.
          </p>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
            {epistemicEntries.map(([tierKey, count]) => {
              const meta = EPISTEMIC_TIER_META[tierKey as EpistemicTier];
              return (
                <div key={tierKey} style={{ display: 'grid', gridTemplateColumns: '185px 1fr 34px', alignItems: 'center', gap: 10 }}>
                  <span style={{ fontSize: 12, fontWeight: 500, color: meta?.color || 'var(--ink-secondary)' }}>
                    {meta?.label || formatStudyDesign(tierKey)}
                  </span>
                  <div className="meter-track" style={{ height: 9 }}>
                    <div
                      style={{
                        width: `${(count / maxEpistemic) * 100}%`,
                        background: meta?.color || 'var(--accent)',
                      }}
                    />
                  </div>
                  <span style={{ fontFamily: 'var(--mono)', fontSize: 11.5, textAlign: 'right', color: 'var(--muted)' }}>
                    {count}
                  </span>
                </div>
              );
            })}
          </div>
        </section>
      )}

      {/* 6. Evidence Design Pyramid */}
      <section className="chart-panel">
        <h3 className="chart-title" style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
          Evidence Quality &amp; Study Design Mix
          <MetricInfo metricId="evidence_pyramid" />
        </h3>
        <p className="chart-subtitle">
          Distribution across all {analysis.corpus_stats.total_papers} surveyed papers · Median empirical sample N ={' '}
          {analysis.corpus_stats.median_sample_size != null
            ? analysis.corpus_stats.median_sample_size.toLocaleString()
            : 'N/A'}
          {' '}· Full-text OA: {analysis.corpus_stats.full_text_count} ({analysis.corpus_stats.full_text_pct}%).
        </p>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 9 }}>
          {evidenceEntries.map(([design, count]) => (
            <div key={design} style={{ display: 'grid', gridTemplateColumns: '165px 1fr 40px', alignItems: 'center', gap: 10 }}>
              <span style={{ fontSize: 12, color: 'var(--ink-secondary)', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
                {formatStudyDesign(design)}
              </span>
              <div className="meter-track" style={{ height: 9 }}>
                <div style={{ width: `${(count / maxEvidence) * 100}%`, background: 'var(--accent)' }} />
              </div>
              <span style={{ fontFamily: 'var(--mono)', fontSize: 11.5, textAlign: 'right', color: 'var(--muted)' }}>
                {count}
              </span>
            </div>
          ))}
        </div>
      </section>

      {/* 7. WEIRD Research Bias & Geographic Coverage */}
      <section className="chart-panel">
        <h3 className="chart-title" style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
          WEIRD Geographic Research Bias
          <MetricInfo
            metricId="weird_bias"
            liveContextTitle="Institutional Origin Breakdown"
            liveRows={[
              { label: 'WEIRD-Led Works', value: `${analysis.weird_analysis.weird_pct}%` },
              { label: 'Non-WEIRD-Led Works', value: `${analysis.weird_analysis.non_weird_pct}%` },
              { label: 'Geolocated Works', value: `${analysis.weird_analysis.known_geo_count}` },
              { label: 'Unlocated Works', value: `${analysis.weird_analysis.unknown_geo_count}` },
            ]}
          />
        </h3>
        <p className="chart-subtitle">
          First-author institutional regions across {analysis.weird_analysis.known_geo_count} geolocated works
          ({analysis.weird_analysis.unknown_geo_count} unlocated).
        </p>
        <div style={{ marginBottom: 14 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12.5, fontWeight: 600, marginBottom: 5 }}>
            <span>WEIRD Institutions: {analysis.weird_analysis.weird_pct}%</span>
            <span>Non-WEIRD: {analysis.weird_analysis.non_weird_pct}%</span>
          </div>
          <div className="meter-track" style={{ height: 12 }}>
            <div style={{ width: `${analysis.weird_analysis.weird_pct}%`, background: 'var(--social)' }} />
            <div style={{ width: `${analysis.weird_analysis.non_weird_pct}%`, background: 'var(--psycho)' }} />
          </div>
        </div>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
          {regionEntries.map(([region, count]) => (
            <div key={region} style={{ display: 'grid', gridTemplateColumns: '170px 1fr 38px', alignItems: 'center', gap: 10 }}>
              <span style={{ fontSize: 12, color: 'var(--ink-secondary)' }}>{region}</span>
              <div className="meter-track" style={{ height: 8 }}>
                <div style={{ width: `${(count / maxRegion) * 100}%`, background: 'var(--bio)' }} />
              </div>
              <span style={{ fontFamily: 'var(--mono)', fontSize: 11.5, textAlign: 'right', color: 'var(--muted)' }}>
                {count}
              </span>
            </div>
          ))}
        </div>
      </section>

      {/* 8. Comorbidity Likelihood Bar Chart */}
      <section className="chart-panel full-span">
        <h3 className="chart-title" style={{ display: 'inline-flex', alignItems: 'center', gap: 7 }}>
          Linked Comorbidity &amp; Overlap Profile
          <MetricInfo metricId="comorbidity_likelihood" />
        </h3>
        <p className="chart-subtitle">
          Normalized comorbidity likelihood across connected conditions (green badge indicates directly updated from cataloged literature).
        </p>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: 12 }}>
          {comorbEdges.map((edge) => {
            const otherId = edge.source_id === currentId ? edge.target_id : edge.source_id;
            const other = diagnosisLookup.get(otherId);
            return (
              <div
                key={edge.id}
                style={{
                  padding: '10px 12px',
                  border: '1px solid var(--border)',
                  borderRadius: 8,
                  background: 'var(--bg)',
                }}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8, marginBottom: 6 }}>
                  <span style={{ fontWeight: 600, fontSize: 13 }}>{other?.short_name || otherId}</span>
                  <span style={{ fontFamily: 'var(--mono)', fontSize: 11.5, color: 'var(--accent)' }}>
                    {edge.odds_ratio ? `OR ${edge.odds_ratio}` : ''}
                    {edge.odds_ratio && edge.co_occurrence_pct ? ' · ' : ''}
                    {edge.co_occurrence_pct ? `${edge.co_occurrence_pct}%` : ''}
                    {!edge.odds_ratio && !edge.co_occurrence_pct ? `${Math.round(edge.likelihood_score * 100)}%` : ''}
                  </span>
                </div>
                <div className="meter-track" style={{ height: 7, marginBottom: 5 }}>
                  <div
                    style={{
                      width: `${Math.round(edge.likelihood_score * 100)}%`,
                      background:
                        edge.evidence_source === 'literature_verified'
                          ? 'var(--status-researched)'
                          : 'var(--accent)',
                    }}
                  />
                </div>
                <div style={{ fontSize: 11, color: 'var(--muted)' }}>
                  {edge.evidence_source === 'literature_verified'
                    ? `Literature-verified (${edge.supporting_paper_ids.length} paper${edge.supporting_paper_ids.length === 1 ? '' : 's'})`
                    : 'Baseline epidemiological estimate'}
                </div>
              </div>
            );
          })}
        </div>
      </section>
    </div>
  );
}
