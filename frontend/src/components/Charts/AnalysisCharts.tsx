import { useState } from 'react';
import type { AnalysisArtifact, ComorbidityEdge, DiagnosisNode, EpistemicTier } from '../../types';
import { DISCIPLINE_META, EPISTEMIC_TIER_META, formatStudyDesign } from '../../utils/format';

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

  const cm = analysis.citation_matrix;
  const maxTimeline = Math.max(1, ...analysis.publication_timeline.map((d) => d.total));
  const evidenceEntries = Object.entries(analysis.evidence_pyramid).sort((a, b) => b[1] - a[1]);
  const maxEvidence = Math.max(1, ...evidenceEntries.map(([, c]) => c));
  const regionEntries = Object.entries(analysis.weird_analysis.by_region || {});
  const maxRegion = Math.max(1, ...regionEntries.map(([, c]) => c));
  const eraEntries = Object.entries(analysis.bps_by_era || {});
  const epistemicEntries = Object.entries(analysis.epistemic_distribution || {}).filter(([, c]) => c > 0);
  const maxEpistemic = Math.max(1, ...epistemicEntries.map(([, c]) => c));

  const comorbEdges = edges
    .filter((e) => e.relationship_type === 'COMORBID_WITH' || e.odds_ratio != null || e.co_occurrence_pct != null)
    .slice(0, 10);

  return (
    <div className="charts-grid">
      {preliminary && (
        <div className="alert-banner warn full-span" style={{ margin: 0 }}>
          <strong>Preliminary Bibliometric Analysis (Wave 0):</strong> Computed directly from OpenAlex, NCBI PubMed/PMC,
          and Stanford Encyclopedia of Philosophy metadata ({analysis.corpus_stats.total_papers} cataloged papers).
          Biopsychosocial weights, epistemic tier classifications, and full narrative synthesis become available once
          deep paper extraction and Executive Hub synthesis run for this condition.
        </div>
      )}

      {/* 1. Interdisciplinary Citation Matrix */}
      <section className="chart-panel full-span">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 16, flexWrap: 'wrap' }}>
          <div>
            <h3 className="chart-title">Interdisciplinary Citation &amp; Communication Matrix</h3>
            <p className="chart-subtitle">
              Row = citing discipline; Column = cited discipline. Diagonal cells reveal disciplinary silos (self-citation);
              off-diagonal heat reveals active cross-disciplinary dialogue. ({cm.resolved_reference_edges} resolved citation links)
            </p>
          </div>
          <div style={{ textAlign: 'right' }}>
            <div className="kv-label">Interdisciplinary Cohesion</div>
            <div style={{ fontFamily: 'var(--serif)', fontSize: 28, fontWeight: 600 }}>
              {cm.cross_discipline_index.toFixed(1)}
              <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
            </div>
          </div>
        </div>

        <div style={{ overflowX: 'auto', marginTop: 8 }}>
          <table style={{ width: '100%', borderCollapse: 'separate', borderSpacing: 4, fontSize: 12 }}>
            <thead>
              <tr>
                <th style={{ textAlign: 'left', color: 'var(--muted)', fontWeight: 600, padding: '4px 6px' }}>
                  Citing ↓ / Cited →
                </th>
                {cm.disciplines.map((d) => (
                  <th
                    key={d}
                    style={{
                      textAlign: 'center',
                      color: 'var(--muted)',
                      fontWeight: 600,
                      padding: '4px 6px',
                      minWidth: 78,
                    }}
                  >
                    {DISCIPLINE_META[d]?.short || d}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {cm.disciplines.map((srcDisc, i) => (
                <tr key={srcDisc}>
                  <td style={{ fontWeight: 600, padding: '6px 8px', whiteSpace: 'nowrap' }}>
                    <span
                      className="legend-dot"
                      style={{ background: DISCIPLINE_META[srcDisc]?.color || '#666', marginRight: 7 }}
                    />
                    {DISCIPLINE_META[srcDisc]?.short || srcDisc}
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
                          padding: '9px 6px',
                          borderRadius: 5,
                          fontFamily: 'var(--mono)',
                          fontSize: 11.5,
                          border: isDiag ? '1px dashed var(--border-strong)' : '1px solid var(--border)',
                          cursor: 'default',
                        }}
                      >
                        {count > 0 ? `${Math.round(share * 100)}%` : '·'}
                      </td>
                    );
                  })}
                </tr>
              ))}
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
              ? `${DISCIPLINE_META[hoveredCell.src]?.label || hoveredCell.src} → ${
                  DISCIPLINE_META[hoveredCell.tgt]?.label || hoveredCell.tgt
                }: ${Math.round(hoveredCell.share * 100)}% (${hoveredCell.count} citation${hoveredCell.count === 1 ? '' : 's'})`
              : cm.note}
          </span>
          {cm.strongest_bridges.length > 0 && (
            <span>
              Strongest bridge:{' '}
              <strong style={{ color: 'var(--ink)' }}>
                {DISCIPLINE_META[cm.strongest_bridges[0].source_discipline]?.short} →{' '}
                {DISCIPLINE_META[cm.strongest_bridges[0].target_discipline]?.short} (
                {Math.round(cm.strongest_bridges[0].citation_share * 100)}%)
              </strong>
            </span>
          )}
        </div>
      </section>

      {/* 2. Publication Trajectory by Decade */}
      <section className="chart-panel">
        <h3 className="chart-title">Historical Research Volume by Decade</h3>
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

      {/* 3. Biopsychosocial Divergence by Discipline */}
      <section className="chart-panel">
        <h3 className="chart-title">Biopsychosocial Framing by Discipline</h3>
        <p className="chart-subtitle">
          How heavily each discipline emphasizes biological, psychological, vs. social/structural causal accounts.
        </p>
        <div style={{ display: 'flex', gap: 14, fontSize: 11.5, marginBottom: 12 }}>
          <span><span className="legend-dot" style={{ background: 'var(--bio)', marginRight: 5 }} />Biological</span>
          <span><span className="legend-dot" style={{ background: 'var(--psycho)', marginRight: 5 }} />Psychological</span>
          <span><span className="legend-dot" style={{ background: 'var(--social)', marginRight: 5 }} />Social / Structural</span>
        </div>
        {Object.keys(analysis.bps_by_discipline).length > 0 ? (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
            {Object.entries(analysis.bps_by_discipline).map(([disc, bps]) => (
              <div key={disc}>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12, marginBottom: 4 }}>
                  <span style={{ fontWeight: 500 }}>{DISCIPLINE_META[disc]?.label || disc}</span>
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

      {/* 4. Historical Biopsychosocial Framing Shift by Era (NEW Phase 2 Chart) */}
      {eraEntries.length > 0 && (
        <section className="chart-panel">
          <h3 className="chart-title">Historical Framing Shift by Era</h3>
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

      {/* 5. Epistemic Consensus vs. Heterodox/Fringe Distribution (NEW Phase 2 Chart) */}
      {epistemicEntries.length > 0 && (
        <section className="chart-panel">
          <h3 className="chart-title">Epistemic Spectrum of Cataloged Literature</h3>
          <p className="chart-subtitle">
            Classification of extracted papers across mainstream consensus, active debate, heterodox minority, and fringe/historical work.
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
        <h3 className="chart-title">Evidence Quality &amp; Study Design Mix</h3>
        <p className="chart-subtitle">
          Distribution of cataloged papers by methodology · Median empirical sample N ={' '}
          {analysis.corpus_stats.median_sample_size != null
            ? analysis.corpus_stats.median_sample_size.toLocaleString()
            : 'N/A'}
          {' '}· Full-text OA coverage: {analysis.corpus_stats.full_text_pct}%.
        </p>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 9 }}>
          {evidenceEntries.map(([design, count]) => (
            <div key={design} style={{ display: 'grid', gridTemplateColumns: '165px 1fr 34px', alignItems: 'center', gap: 10 }}>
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
        <h3 className="chart-title">WEIRD Geographic Research Bias</h3>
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
            <div key={region} style={{ display: 'grid', gridTemplateColumns: '170px 1fr 34px', alignItems: 'center', gap: 10 }}>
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
        <h3 className="chart-title">Linked Comorbidity &amp; Overlap Profile</h3>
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
