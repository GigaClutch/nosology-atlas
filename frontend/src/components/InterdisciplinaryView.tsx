import { useEffect, useMemo, useState } from 'react';
import { ArrowLeftRight, ArrowRight, Eye, Layers, Search } from 'lucide-react';
import { fetchInterdisciplinaryAtlas } from '../api';
import type {
  AggregatedMatrixBlock,
  ConditionEpistemicRow,
  InterdisciplinaryAtlasPayload,
} from '../types';
import { CLUSTER_META, DISCIPLINE_META, STATUS_LABELS } from '../utils/format';
import { MetricInfo } from './MetricInfo';

interface InterdisciplinaryViewProps {
  onOpenDossier: (id: string) => void;
  onSelectCondition?: (id: string) => void;
}

type AxisKey =
  | 'cohesion'
  | 'controversy_index'
  | 'validity_index'
  | 'bps_bio'
  | 'framing_divergence'
  | 'weird_pct'
  | 'research_depth_score';

const AXIS_OPTIONS: { key: AxisKey; label: string; unit: string; domain: [number, number] }[] = [
  { key: 'cohesion', label: 'Interdisciplinary Cohesion', unit: '/100', domain: [0, 100] },
  { key: 'controversy_index', label: 'Controversy & Debate Index', unit: '/100', domain: [0, 100] },
  { key: 'validity_index', label: 'Construct Validity Index', unit: '/100', domain: [0, 100] },
  { key: 'bps_bio', label: 'Biological Causal Weight', unit: '%', domain: [0, 100] },
  { key: 'framing_divergence', label: 'BPS Framing Divergence', unit: '/100', domain: [0, 100] },
  { key: 'weird_pct', label: 'WEIRD Institutional Share', unit: '%', domain: [0, 100] },
  { key: 'research_depth_score', label: 'Research Depth Score', unit: '/100', domain: [0, 100] },
];

type LeaderboardSort = 'silo_desc' | 'cohesion_desc' | 'divergence_desc' | 'weird_desc' | 'depth_desc' | 'papers_desc' | 'blindspots_desc';

export function InterdisciplinaryView({ onOpenDossier }: InterdisciplinaryViewProps) {
  const [data, setData] = useState<InterdisciplinaryAtlasPayload | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  // Section 1: Global Matrix scope
  const [matrixScope, setMatrixScope] = useState<string>('all');
  const [hoveredPair, setHoveredPair] = useState<{ i: number; j: number } | null>(null);

  // Section 2: 2D Epistemic Map
  const [xAxis, setXAxis] = useState<AxisKey>('cohesion');
  const [yAxis, setYAxis] = useState<AxisKey>('controversy_index');
  const [scatterFilter, setScatterFilter] = useState<string>('all');
  const [hoveredPoint, setHoveredPoint] = useState<ConditionEpistemicRow | null>(null);

  // Section 3: Outside-View Discipline Comparator
  const [discA, setDiscA] = useState<string>('philosophy_of_psychiatry');
  const [discB, setDiscB] = useState<string>('psychiatry');
  const [compDiagId, setCompDiagId] = useState<string>('schizophrenia');

  // Section 4: Blind-Spot & Depth Leaderboard
  const [tableQuery, setTableQuery] = useState('');
  const [tableSort, setTableSort] = useState<LeaderboardSort>('silo_desc');
  const [tableOnlyAudited, setTableOnlyAudited] = useState(false);

  useEffect(() => {
    let active = true;
    setLoading(true);
    fetchInterdisciplinaryAtlas()
      .then((payload) => {
        if (!active) return;
        setData(payload);
        // Pick an audited condition that has perspectives for both default disciplines if available
        const withBoth = payload.conditions.find(
          (c) => c.perspectives?.philosophy_of_psychiatry && c.perspectives?.psychiatry
        );
        if (withBoth) setCompDiagId(withBoth.id);
        setError('');
      })
      .catch((err) => {
        if (!active) return;
        setError(err instanceof Error ? err.message : 'Failed to load Interdisciplinary Observatory data.');
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, []);

  const activeMatrix: AggregatedMatrixBlock | null = useMemo(() => {
    if (!data) return null;
    if (matrixScope === 'all') return data.global_matrix;
    if (matrixScope.startsWith('status:')) {
      const k = matrixScope.slice('status:'.length);
      return data.status_matrices[k] || data.global_matrix;
    }
    if (matrixScope.startsWith('cluster:')) {
      const k = matrixScope.slice('cluster:'.length);
      return data.cluster_matrices[k] || data.global_matrix;
    }
    return data.global_matrix;
  }, [data, matrixScope]);

  const scatterPoints = useMemo(() => {
    if (!data) return [];
    return data.conditions.filter((c) => {
      if (scatterFilter === 'audited' && !c.is_audited) return false;
      if (scatterFilter === 'core_dsm_icd' && c.status !== 'core_dsm_icd') return false;
      if (scatterFilter === 'contested_emerging' && c.status !== 'contested_emerging') return false;
      if (scatterFilter === 'historical' && c.status !== 'historical') return false;
      const xv = c[xAxis];
      const yv = c[yAxis];
      return xv != null && yv != null && Number.isFinite(xv) && Number.isFinite(yv);
    });
  }, [data, xAxis, yAxis, scatterFilter]);

  const auditedWithPerspectives = useMemo(() => {
    if (!data) return [];
    return data.conditions.filter((c) => Object.keys(c.perspectives || {}).length >= 2);
  }, [data]);

  const selectedCompCondition = useMemo(() => {
    if (!auditedWithPerspectives.length) return null;
    return (
      auditedWithPerspectives.find((c) => c.id === compDiagId) ||
      auditedWithPerspectives.find((c) => c.perspectives[discA] && c.perspectives[discB]) ||
      auditedWithPerspectives[0]
    );
  }, [auditedWithPerspectives, compDiagId, discA, discB]);

  const leaderboardRows = useMemo(() => {
    if (!data) return [];
    const q = tableQuery.trim().toLowerCase();
    return data.conditions
      .filter((c) => {
        if (tableOnlyAudited && !c.is_audited) return false;
        if (q) {
          const hay = `${c.name} ${c.short_name} ${c.cluster} ${c.status}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      })
      .sort((a, b) => {
        switch (tableSort) {
          case 'silo_desc':
            return (b.silo_index ?? -1) - (a.silo_index ?? -1);
          case 'cohesion_desc':
            return (b.cohesion ?? -1) - (a.cohesion ?? -1);
          case 'divergence_desc':
            return b.framing_divergence - a.framing_divergence;
          case 'weird_desc':
            return (b.weird_pct ?? -1) - (a.weird_pct ?? -1);
          case 'depth_desc':
            return (b.research_depth_score ?? -1) - (a.research_depth_score ?? -1);
          case 'papers_desc':
            return b.paper_count - a.paper_count;
          case 'blindspots_desc':
            return (
              b.missing_outside_views.length - a.missing_outside_views.length ||
              (b.silo_index ?? 0) - (a.silo_index ?? 0)
            );
          default:
            return 0;
        }
      });
  }, [data, tableQuery, tableSort, tableOnlyAudited]);

  if (loading) {
    return (
      <div className="obs-page">
        <p style={{ color: 'var(--muted)' }}>Aggregating cross-disciplinary citation boundaries across all 100 conditions…</p>
      </div>
    );
  }

  if (error || !data || !activeMatrix) {
    return (
      <div className="obs-page">
        <div className="alert-banner error">{error || 'Unable to load Interdisciplinary Observatory.'}</div>
      </div>
    );
  }

  const s = data.summary;
  const topWall = s.widest_asymmetric_wall;
  const profA = data.discipline_profiles.find((p) => p.discipline === discA);
  const profB = data.discipline_profiles.find((p) => p.discipline === discB);
  const idxA = data.global_matrix.disciplines.indexOf(discA);
  const idxB = data.global_matrix.disciplines.indexOf(discB);
  const shareAB = idxA >= 0 && idxB >= 0 ? (data.global_matrix.matrix[idxA]?.[idxB] ?? 0) * 100 : 0;
  const shareBA = idxA >= 0 && idxB >= 0 ? (data.global_matrix.matrix[idxB]?.[idxA] ?? 0) * 100 : 0;
  const cntAB = idxA >= 0 && idxB >= 0 ? data.global_matrix.raw_counts[idxA]?.[idxB] ?? 0 : 0;
  const cntBA = idxA >= 0 && idxB >= 0 ? data.global_matrix.raw_counts[idxB]?.[idxA] ?? 0 : 0;

  const xMeta = AXIS_OPTIONS.find((a) => a.key === xAxis)!;
  const yMeta = AXIS_OPTIONS.find((a) => a.key === yAxis)!;

  return (
    <div className="obs-page">
      {/* Editorial Outside-View Header */}
      <header className="obs-hero">
        <div className="meta-row" style={{ marginBottom: 8 }}>
          <span className="tag tag-core">
            <Eye size={12} /> Philosophy-of-Science Outside View
          </span>
          <span className="tag">
            <Layers size={12} /> 7 Disciplines · {s.total_conditions} Conditions · {s.audited_hubs} Audited Hubs
          </span>
        </div>
        <h1 className="obs-title">Interdisciplinary Meta-Research Observatory</h1>
        <p className="obs-lead">
          Psychiatric nosology sits at the fault line of medicine, psychology, neuroscience, sociology, philosophy, public
          health, and lived experience — yet practitioners inside any single field rarely see the citation walls and
          conceptual blind spots surrounding their own paradigm. This observatory aggregates empirical reference graphs
          and causal framings across all <strong>{s.total_conditions}</strong> diagnoses to make invisible disciplinary
          boundaries visible.
        </p>

        {/* 6-Card Global KPI Strip */}
        <div className="obs-kpi-grid">
          <div className="metric-panel">
            <div className="metric-panel-label">
              <span>Atlas Corpus Surveyed</span>
              <MetricInfo
                metricId="research_depth_score"
                liveContextTitle="Global Atlas Corpus"
                liveRows={[
                  { label: 'Total Surveyed Works', value: s.total_papers_scanned.toLocaleString() },
                  { label: 'Deeply Extracted Core', value: s.total_papers_extracted.toLocaleString() },
                  { label: 'Open-Access Full Texts', value: s.total_full_texts.toLocaleString() },
                  { label: 'Median Research Depth', value: `${s.median_research_depth.toFixed(1)} / 100` },
                ]}
              />
            </div>
            <div className="metric-panel-value">{s.total_papers_scanned.toLocaleString()}</div>
            <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>
              {s.total_papers_extracted.toLocaleString()} deep-extracted · median depth {s.median_research_depth.toFixed(1)}
            </div>
          </div>

          <div className="metric-panel">
            <div className="metric-panel-label">
              <span>Resolved Citation Links</span>
              <MetricInfo metricId="citation_matrix" />
            </div>
            <div className="metric-panel-value">{s.total_resolved_citation_edges.toLocaleString()}</div>
            <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>
              Empirical OpenAlex &amp; PubMed reference edges
            </div>
          </div>

          <div className="metric-panel">
            <div className="metric-panel-label">
              <span>Global Cohesion / Siloing</span>
              <MetricInfo
                metricId="interdisciplinary_cohesion"
                liveContextTitle="Atlas-Wide Citation Flow"
                liveRows={[
                  { label: 'Cross-Discipline Cohesion', value: `${s.global_cohesion.toFixed(1)} / 100` },
                  { label: 'Intra-Discipline Silo Rate', value: `${s.global_silo_index.toFixed(1)}%` },
                  { label: 'Resolved Reference Edges', value: s.total_resolved_citation_edges.toLocaleString() },
                ]}
              />
            </div>
            <div className="metric-panel-value">
              {s.global_cohesion.toFixed(1)}
              <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
            </div>
            <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>
              {s.global_silo_index.toFixed(1)}% intra-disciplinary self-citation
            </div>
          </div>

          <div className="metric-panel">
            <div className="metric-panel-label">
              <span>Widest One-Way Wall</span>
              <MetricInfo metricId="asymmetric_boundary" />
            </div>
            {s.citation_matrix_recalibration ? (
              <>
                <div style={{ display: 'flex', alignItems: 'center', gap: 6, marginBottom: 4, flexWrap: 'wrap' }}>
                  <span
                    className="tag"
                    style={{
                      background: 'color-mix(in srgb, #b45309 14%, var(--surface))',
                      color: '#b45309',
                      borderColor: 'color-mix(in srgb, #b45309 35%, var(--border))',
                      fontWeight: 600,
                    }}
                  >
                    Under Methodology Review
                  </span>
                </div>
                <div style={{ fontSize: 11.5, color: 'var(--muted)', lineHeight: 1.4 }}>
                  Reference classifier updated to symmetric unclassified-aware matching; re-resolving corpus edges before
                  publishing headline wall figures.
                </div>
              </>
            ) : topWall ? (
              <>
                <div style={{ fontFamily: 'var(--serif)', fontSize: 17, fontWeight: 600, lineHeight: 1.2, marginBottom: 4 }}>
                  {DISCIPLINE_META[topWall.citing_discipline]?.short} → {DISCIPLINE_META[topWall.cited_discipline]?.short}
                </div>
                <div style={{ fontSize: 11.5, color: 'var(--social)', fontFamily: 'var(--mono)', fontWeight: 600 }}>
                  {topWall.citing_to_cited_pct}% vs {topWall.cited_to_citing_pct}% (+{topWall.asymmetry_gap_pp}pp)
                </div>
              </>
            ) : (
              <div className="metric-panel-value">—</div>
            )}
          </div>

          <div className="metric-panel">
            <div className="metric-panel-label">
              <span>Mean Framing Divergence</span>
              <MetricInfo metricId="bps_framing_divergence" />
            </div>
            <div className="metric-panel-value">
              {s.mean_framing_divergence.toFixed(1)}
              <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
            </div>
            <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>
              Cross-field Bio / Psy / Social disagreement
            </div>
          </div>

          <div className="metric-panel">
            <div className="metric-panel-label">
              <span>Mean WEIRD Bias</span>
              <MetricInfo metricId="weird_bias" />
            </div>
            <div className="metric-panel-value">{s.mean_weird_pct.toFixed(1)}%</div>
            <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>
              First-author Western institutional share
            </div>
          </div>
        </div>
      </header>

      {/* SECTION 1: Global 7×7 Citation Matrix & Asymmetric Boundary Detector */}
      <section className="chart-panel">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 16, flexWrap: 'wrap', marginBottom: 12 }}>
          <div>
            <div className="kv-label">Section 1 · Empirical Citation Walls</div>
            <h2 className="chart-title" style={{ fontSize: 22, display: 'inline-flex', alignItems: 'center', gap: 8 }}>
              Global 7×7 Cross-Discipline Citation Matrix
              <MetricInfo
                metricId="citation_matrix"
                liveContextTitle="Active Matrix Scope"
                liveRows={[
                  { label: 'Resolved Citation Edges', value: activeMatrix.total_edges.toLocaleString() },
                  { label: 'Cross-Discipline Cohesion', value: `${activeMatrix.cohesion.toFixed(1)} / 100` },
                  { label: 'Self-Citation Silo Rate', value: `${activeMatrix.silo_index.toFixed(1)}%` },
                ]}
              />
            </h2>
            <p className="chart-subtitle" style={{ marginBottom: 0 }}>
              Hover any cell to compare both directions simultaneously (`A → B` vs `B → A`). Diagonal dashed cells show
              self-citation silos; blue off-diagonal cells show cross-disciplinary uptake.
            </p>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 10, flexWrap: 'wrap' }}>
            <select
              id="obs-matrix-scope"
              className="select-field"
              aria-label="Filter global citation matrix scope"
              value={matrixScope}
              onChange={(e) => setMatrixScope(e.target.value)}
            >
              <option value="all">All 100 Conditions ({data.global_matrix.total_edges.toLocaleString()} links)</option>
              <optgroup label="By Nosological Status">
                {Object.entries(data.status_matrices).map(([st, mat]) => (
                  <option key={st} value={`status:${st}`}>
                    {STATUS_LABELS[st as keyof typeof STATUS_LABELS] || st} ({mat.total_edges.toLocaleString()} links)
                  </option>
                ))}
              </optgroup>
              <optgroup label="By Diagnostic Cluster">
                {Object.entries(data.cluster_matrices).map(([cl, mat]) => (
                  <option key={cl} value={`cluster:${cl}`}>
                    {CLUSTER_META[cl]?.label || cl} ({mat.total_edges.toLocaleString()} links)
                  </option>
                ))}
              </optgroup>
            </select>
            <div style={{ fontFamily: 'var(--mono)', fontSize: 12, color: 'var(--muted)' }}>
              Cohesion <strong style={{ color: 'var(--ink)' }}>{activeMatrix.cohesion.toFixed(1)}</strong> · Silo{' '}
              <strong style={{ color: 'var(--social)' }}>{activeMatrix.silo_index.toFixed(1)}%</strong>
            </div>
          </div>
        </div>

        <div style={{ overflowX: 'auto' }}>
          <table style={{ width: '100%', borderCollapse: 'separate', borderSpacing: 4, fontSize: 12 }}>
            <thead>
              <tr>
                <th style={{ textAlign: 'left', color: 'var(--muted)', padding: '4px 6px' }}>Citing ↓ / Cited →</th>
                {activeMatrix.disciplines.map((d) => (
                  <th key={d} style={{ textAlign: 'center', color: 'var(--muted)', padding: '4px 6px', minWidth: 82 }}>
                    {DISCIPLINE_META[d]?.short || d}
                  </th>
                ))}
                <th style={{ textAlign: 'right', color: 'var(--muted)', padding: '4px 6px' }}>Self-Cite</th>
              </tr>
            </thead>
            <tbody>
              {activeMatrix.disciplines.map((srcDisc, i) => (
                <tr key={srcDisc}>
                  <td style={{ fontWeight: 600, padding: '6px 8px', whiteSpace: 'nowrap' }}>
                    <span
                      className="legend-dot"
                      style={{ background: DISCIPLINE_META[srcDisc]?.color || '#666', marginRight: 7 }}
                    />
                    {DISCIPLINE_META[srcDisc]?.short || srcDisc}
                  </td>
                  {activeMatrix.disciplines.map((tgtDisc, j) => {
                    const share = activeMatrix.matrix[i]?.[j] ?? 0;
                    const count = activeMatrix.raw_counts[i]?.[j] ?? 0;
                    const isDiag = i === j;
                    const isHover = hoveredPair && (
                      (hoveredPair.i === i && hoveredPair.j === j) ||
                      (hoveredPair.i === j && hoveredPair.j === i)
                    );
                    const alpha = Math.min(0.88, share * 1.15);
                    const bg =
                      count === 0
                        ? 'var(--surface-subtle)'
                        : isDiag
                          ? `color-mix(in srgb, var(--social) ${Math.round(alpha * 100)}%, var(--surface))`
                          : `color-mix(in srgb, var(--accent) ${Math.round(alpha * 100)}%, var(--surface))`;
                    return (
                      <td
                        key={tgtDisc}
                        onMouseEnter={() => setHoveredPair({ i, j })}
                        onMouseLeave={() => setHoveredPair(null)}
                        onClick={() => {
                          if (i !== j) {
                            setDiscA(srcDisc);
                            setDiscB(tgtDisc);
                          }
                        }}
                        style={{
                          background: bg,
                          color: alpha > 0.52 ? '#ffffff' : 'var(--ink)',
                          textAlign: 'center',
                          padding: '9px 6px',
                          borderRadius: 5,
                          fontFamily: 'var(--mono)',
                          fontSize: 11.5,
                          border: isHover
                            ? '2px solid var(--ink)'
                            : isDiag
                              ? '1px dashed var(--border-strong)'
                              : '1px solid var(--border)',
                          cursor: i !== j ? 'pointer' : 'default',
                        }}
                        title={
                          i !== j
                            ? `Click to compare ${DISCIPLINE_META[srcDisc]?.short} vs ${DISCIPLINE_META[tgtDisc]?.short} below`
                            : 'Intra-disciplinary self-citation'
                        }
                      >
                        {count > 0 ? `${(share * 100).toFixed(1)}%` : '·'}
                      </td>
                    );
                  })}
                  <td style={{ fontFamily: 'var(--mono)', fontSize: 11.5, textAlign: 'right', color: 'var(--muted)', padding: '6px' }}>
                    {(activeMatrix.self_citation_rates[srcDisc] ?? 0).toFixed(1)}%
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {/* Bidirectional Hover Readout */}
        <div className="obs-hover-bar">
          {hoveredPair ? (
            hoveredPair.i === hoveredPair.j ? (
              <span>
                <strong>{DISCIPLINE_META[activeMatrix.disciplines[hoveredPair.i]]?.label}</strong> self-citation rate:{' '}
                <strong>{((activeMatrix.matrix[hoveredPair.i]?.[hoveredPair.j] ?? 0) * 100).toFixed(1)}%</strong> (
                {(activeMatrix.raw_counts[hoveredPair.i]?.[hoveredPair.j] ?? 0).toLocaleString()} intra-disciplinary links)
              </span>
            ) : (
              <span>
                <strong>
                  {DISCIPLINE_META[activeMatrix.disciplines[hoveredPair.i]]?.short} →{' '}
                  {DISCIPLINE_META[activeMatrix.disciplines[hoveredPair.j]]?.short}:
                </strong>{' '}
                {((activeMatrix.matrix[hoveredPair.i]?.[hoveredPair.j] ?? 0) * 100).toFixed(1)}% (
                {(activeMatrix.raw_counts[hoveredPair.i]?.[hoveredPair.j] ?? 0).toLocaleString()} refs)
                {'  ⇄  '}
                <strong>
                  {DISCIPLINE_META[activeMatrix.disciplines[hoveredPair.j]]?.short} →{' '}
                  {DISCIPLINE_META[activeMatrix.disciplines[hoveredPair.i]]?.short}:
                </strong>{' '}
                {((activeMatrix.matrix[hoveredPair.j]?.[hoveredPair.i] ?? 0) * 100).toFixed(1)}% (
                {(activeMatrix.raw_counts[hoveredPair.j]?.[hoveredPair.i] ?? 0).toLocaleString()} refs)
                {' · '}
                <span style={{ color: 'var(--accent)' }}>Click cell to open in Comparator below</span>
              </span>
            )
          ) : (
            <span>
              Tip: Hover any cell to inspect bidirectional citation asymmetry, or click any off-diagonal cell to load that
              discipline pair into the Outside-View Comparator below.
            </span>
          )}
        </div>

        {/* Asymmetric Boundary Detector Cards */}
        {data.asymmetric_boundaries.length > 0 && (
          <div style={{ marginTop: 22 }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 10, flexWrap: 'wrap' }}>
              <h3 className="chart-title" style={{ fontSize: 17, margin: 0 }}>
                Asymmetric Boundary Detector — Starkest One-Way Citation Walls
              </h3>
              <MetricInfo metricId="asymmetric_boundary" />
              {s.citation_matrix_recalibration && (
                <span
                  className="tag"
                  style={{
                    background: 'color-mix(in srgb, #b45309 14%, var(--surface))',
                    color: '#b45309',
                    borderColor: 'color-mix(in srgb, #b45309 35%, var(--border))',
                    fontWeight: 600,
                  }}
                >
                  Under Methodology Review
                </span>
              )}
            </div>
            {s.citation_matrix_recalibration && s.citation_matrix_recalibration_note && (
              <div
                style={{
                  background: 'color-mix(in srgb, #b45309 8%, var(--surface))',
                  border: '1px solid color-mix(in srgb, #b45309 30%, var(--border))',
                  borderRadius: 8,
                  padding: '10px 14px',
                  fontSize: 12.5,
                  lineHeight: 1.5,
                  color: 'var(--ink-secondary)',
                  marginBottom: 12,
                }}
              >
                <strong style={{ color: '#b45309' }}>Methodology note:</strong> {s.citation_matrix_recalibration_note}
              </div>
            )}
            <div className="obs-walls-grid">
              {data.asymmetric_boundaries.slice(0, 6).map((wall) => {
                const srcMeta = DISCIPLINE_META[wall.citing_discipline];
                const tgtMeta = DISCIPLINE_META[wall.cited_discipline];
                return (
                  <article key={`${wall.citing_discipline}-${wall.cited_discipline}`} className="obs-wall-card">
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', gap: 8, marginBottom: 8 }}>
                      <div style={{ fontWeight: 700, fontSize: 13.5 }}>
                        <span className="legend-dot" style={{ background: srcMeta?.color || '#666', marginRight: 5 }} />
                        {srcMeta?.short} → {tgtMeta?.short}
                      </div>
                      <span className="tag" style={{ color: 'var(--social)', fontWeight: 700, fontFamily: 'var(--mono)' }}>
                        +{wall.asymmetry_gap_pp.toFixed(1)}pp ({wall.asymmetry_ratio >= 50 ? '>50×' : `${wall.asymmetry_ratio}×`})
                      </span>
                    </div>

                    <div style={{ display: 'flex', flexDirection: 'column', gap: 6, marginBottom: 10 }}>
                      <div>
                        <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11.5, marginBottom: 2 }}>
                          <span>{srcMeta?.short} cites {tgtMeta?.short}</span>
                          <strong style={{ fontFamily: 'var(--mono)' }}>
                            {wall.citing_to_cited_pct.toFixed(1)}% ({wall.citing_to_cited_count.toLocaleString()})
                          </strong>
                        </div>
                        <div className="meter-track" style={{ height: 7 }}>
                          <div style={{ width: `${Math.min(100, wall.citing_to_cited_pct * 2)}%`, background: 'var(--accent)' }} />
                        </div>
                      </div>
                      <div>
                        <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11.5, marginBottom: 2, color: 'var(--muted)' }}>
                          <span>{tgtMeta?.short} cites {srcMeta?.short}</span>
                          <strong style={{ fontFamily: 'var(--mono)' }}>
                            {wall.cited_to_citing_pct.toFixed(1)}% ({wall.cited_to_citing_count.toLocaleString()})
                          </strong>
                        </div>
                        <div className="meter-track" style={{ height: 7 }}>
                          <div style={{ width: `${Math.min(100, wall.cited_to_citing_pct * 2)}%`, background: 'var(--social)' }} />
                        </div>
                      </div>
                    </div>

                    {wall.top_conditions.length > 0 && (
                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 4, alignItems: 'center' }}>
                        <span style={{ fontSize: 11, color: 'var(--muted)', marginRight: 2 }}>Starkest in:</span>
                        {wall.top_conditions.slice(0, 3).map((tc) => (
                          <button
                            key={tc.id}
                            type="button"
                            className="cite-btn"
                            onClick={() => onOpenDossier(tc.id)}
                            title={`${tc.name}: ${tc.a_to_b_pct}% vs ${tc.b_to_a_pct}%`}
                          >
                            {tc.name}
                          </button>
                        ))}
                      </div>
                    )}
                  </article>
                );
              })}
            </div>
          </div>
        )}
      </section>

      {/* SECTION 2: Interactive 2D Epistemic Landscape Scatter Plot */}
      <section className="chart-panel">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 16, flexWrap: 'wrap', marginBottom: 12 }}>
          <div>
            <div className="kv-label">Section 2 · Atlas-Wide Epistemic Positioning</div>
            <h2 className="chart-title" style={{ fontSize: 22 }}>
              Interactive 2D Epistemic Landscape ({scatterPoints.length} Conditions)
            </h2>
            <p className="chart-subtitle" style={{ marginBottom: 0 }}>
              Plot any two meta-research dimensions across the entire atlas. Shapes encode diagnostic status (● Core, ◆ Contested, ■ Historical); click any point to open its Diagnosis Hub.
            </p>
          </div>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
            <button
              type="button"
              className="btn btn-sm"
              onClick={() => {
                setXAxis('cohesion');
                setYAxis('controversy_index');
              }}
            >
              Preset: Siloed vs. Contested
            </button>
            <button
              type="button"
              className="btn btn-sm"
              onClick={() => {
                setXAxis('bps_bio');
                setYAxis('framing_divergence');
              }}
            >
              Preset: Bio Weight vs. Framing Clash
            </button>
            <button
              type="button"
              className="btn btn-sm"
              onClick={() => {
                setXAxis('validity_index');
                setYAxis('weird_pct');
              }}
            >
              Preset: Validity vs. WEIRD Bias
            </button>
          </div>
        </div>

        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10, alignItems: 'center', marginBottom: 14 }}>
          <label style={{ display: 'inline-flex', alignItems: 'center', gap: 6, fontSize: 12, color: 'var(--muted)' }}>
            X-Axis:
            <select className="select-field" value={xAxis} onChange={(e) => setXAxis(e.target.value as AxisKey)}>
              {AXIS_OPTIONS.map((a) => (
                <option key={a.key} value={a.key}>{a.label}</option>
              ))}
            </select>
          </label>
          <label style={{ display: 'inline-flex', alignItems: 'center', gap: 6, fontSize: 12, color: 'var(--muted)' }}>
            Y-Axis:
            <select className="select-field" value={yAxis} onChange={(e) => setYAxis(e.target.value as AxisKey)}>
              {AXIS_OPTIONS.map((a) => (
                <option key={a.key} value={a.key}>{a.label}</option>
              ))}
            </select>
          </label>
          <select
            className="select-field"
            value={scatterFilter}
            onChange={(e) => setScatterFilter(e.target.value)}
            aria-label="Filter scatter points"
          >
            <option value="all">All Statuses</option>
            <option value="audited">Audited Executive Hubs Only</option>
            <option value="core_dsm_icd">Core DSM-5-TR / ICD-11</option>
            <option value="contested_emerging">Contested / Emerging</option>
            <option value="historical">Historical Constructs</option>
          </select>
        </div>

        <div className="obs-scatter-layout">
          <div className="obs-scatter-svg-wrap">
            <svg viewBox="0 0 740 370" className="obs-scatter-svg" role="img" aria-label="2D Epistemic Scatter Plot">
              {/* Grid lines at 0, 25, 50, 75, 100 */}
              {[0, 25, 50, 75, 100].map((tick) => {
                const x = 62 + (tick / 100) * 645;
                const y = 322 - (tick / 100) * 290;
                return (
                  <g key={tick}>
                    <line x1={x} y1={32} x2={x} y2={322} stroke="var(--border)" strokeDasharray={tick === 50 ? '4 4' : '2 3'} />
                    <text x={x} y={338} textAnchor="middle" fontSize={10.5} fill="var(--muted)" fontFamily="var(--mono)">
                      {tick}
                    </text>
                    <line x1={62} y1={y} x2={707} y2={y} stroke="var(--border)" strokeDasharray={tick === 50 ? '4 4' : '2 3'} />
                    <text x={52} y={y + 4} textAnchor="end" fontSize={10.5} fill="var(--muted)" fontFamily="var(--mono)">
                      {tick}
                    </text>
                  </g>
                );
              })}

              {/* Axis Labels */}
              <text x={385} y={360} textAnchor="middle" fontSize={12} fontWeight={600} fill="var(--ink-secondary)">
                {xMeta.label} ({xMeta.unit}) →
              </text>
              <text
                x={18}
                y={178}
                textAnchor="middle"
                fontSize={12}
                fontWeight={600}
                fill="var(--ink-secondary)"
                transform="rotate(-90 18 178)"
              >
                {yMeta.label} ({yMeta.unit}) →
              </text>

              {/* Condition Points */}
              {scatterPoints.map((c) => {
                const xv = Math.max(0, Math.min(100, Number(c[xAxis] ?? 0)));
                const yv = Math.max(0, Math.min(100, Number(c[yAxis] ?? 0)));
                const cx = 62 + (xv / 100) * 645;
                const cy = 322 - (yv / 100) * 290;
                const color = CLUSTER_META[c.cluster]?.color || '#355c7d';
                const r = c.is_audited ? 6.5 : 4.8;
                const isHov = hoveredPoint?.id === c.id;
                const stroke = isHov ? 'var(--ink)' : c.is_audited ? 'var(--surface)' : 'transparent';

                return (
                  <g
                    key={c.id}
                    style={{ cursor: 'pointer' }}
                    onMouseEnter={() => setHoveredPoint(c)}
                    onMouseLeave={() => setHoveredPoint((prev) => (prev?.id === c.id ? null : prev))}
                    onClick={() => onOpenDossier(c.id)}
                  >
                    {c.status === 'contested_emerging' ? (
                      <polygon
                        points={`${cx},${cy - r - 1.5} ${cx + r + 1.5},${cy} ${cx},${cy + r + 1.5} ${cx - r - 1.5},${cy}`}
                        fill={color}
                        fillOpacity={isHov ? 1 : 0.82}
                        stroke={stroke}
                        strokeWidth={isHov ? 2 : 1.2}
                      />
                    ) : c.status === 'historical' ? (
                      <rect
                        x={cx - r}
                        y={cy - r}
                        width={r * 2}
                        height={r * 2}
                        fill={color}
                        fillOpacity={isHov ? 1 : 0.82}
                        stroke={stroke}
                        strokeWidth={isHov ? 2 : 1.2}
                      />
                    ) : (
                      <circle
                        cx={cx}
                        cy={cy}
                        r={isHov ? r + 2 : r}
                        fill={color}
                        fillOpacity={isHov ? 1 : 0.8}
                        stroke={stroke}
                        strokeWidth={isHov ? 2 : 1.2}
                      />
                    )}
                  </g>
                );
              })}
            </svg>
          </div>

          <aside className="obs-scatter-inspector">
            {hoveredPoint ? (
              <>
                <div className="meta-row" style={{ marginBottom: 6 }}>
                  <span className="tag tag-mono">Rank #{hoveredPoint.prevalence_rank}</span>
                  <span className="tag">{STATUS_LABELS[hoveredPoint.status]}</span>
                </div>
                <h4 style={{ fontFamily: 'var(--serif)', fontSize: 18, margin: '0 0 6px' }}>
                  {hoveredPoint.name}
                </h4>
                <div style={{ fontSize: 12, color: 'var(--muted)', marginBottom: 10 }}>
                  {CLUSTER_META[hoveredPoint.cluster]?.label || hoveredPoint.cluster} · {hoveredPoint.paper_count} works
                </div>
                <div className="obs-inspector-stats">
                  <div><span>{xMeta.label}</span><strong>{hoveredPoint[xAxis] ?? '—'}</strong></div>
                  <div><span>{yMeta.label}</span><strong>{hoveredPoint[yAxis] ?? '—'}</strong></div>
                  <div><span>Research Depth</span><strong>{hoveredPoint.research_depth_score?.toFixed(1) ?? '—'}/100</strong></div>
                  <div><span>WEIRD Share</span><strong>{hoveredPoint.weird_pct != null ? `${hoveredPoint.weird_pct}%` : '—'}</strong></div>
                  <div><span>Framing Divergence</span><strong>{hoveredPoint.framing_divergence.toFixed(1)}/100</strong></div>
                </div>
                <button
                  type="button"
                  className="btn btn-primary btn-sm"
                  style={{ width: '100%', marginTop: 10 }}
                  onClick={() => onOpenDossier(hoveredPoint.id)}
                >
                  Open Diagnosis Hub <ArrowRight size={13} />
                </button>
              </>
            ) : (
              <div style={{ fontSize: 12.5, color: 'var(--muted)', lineHeight: 1.55 }}>
                <strong style={{ color: 'var(--ink)', display: 'block', marginBottom: 6 }}>
                  Hover or click any point
                </strong>
                Inspect where each psychiatric condition sits across validity, controversy, siloing, biological dominance,
                framing clash, and WEIRD bias.
                <div style={{ marginTop: 12, display: 'flex', flexDirection: 'column', gap: 4, fontSize: 12 }}>
                  <span>● Circle = Core DSM-5-TR / ICD-11</span>
                  <span>◆ Diamond = Contested / Emerging</span>
                  <span>■ Square = Historical Construct</span>
                </div>
              </div>
            )}
          </aside>
        </div>
      </section>

      {/* SECTION 3: Outside-View Discipline-vs-Discipline Lens Comparator */}
      <section className="chart-panel">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 16, flexWrap: 'wrap', marginBottom: 14 }}>
          <div>
            <div className="kv-label">Section 3 · The Outside View</div>
            <h2 className="chart-title" style={{ fontSize: 22 }}>
              Discipline-vs-Discipline Lens Comparator
            </h2>
            <p className="chart-subtitle" style={{ marginBottom: 0 }}>
              Compare any two fields head-to-head: bidirectional citation traffic, average biological/psychological/social
              causal ontology, and real framing vs. blind-spot excerpts on the same diagnosis.
            </p>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
            <select className="select-field" value={discA} onChange={(e) => setDiscA(e.target.value)} aria-label="Discipline A">
              {data.disciplines.map((d) => (
                <option key={d} value={d}>{DISCIPLINE_META[d]?.label || d}</option>
              ))}
            </select>
            <button
              type="button"
              className="btn btn-icon"
              onClick={() => {
                setDiscA(discB);
                setDiscB(discA);
              }}
              title="Swap disciplines"
              aria-label="Swap disciplines"
            >
              <ArrowLeftRight size={14} />
            </button>
            <select className="select-field" value={discB} onChange={(e) => setDiscB(e.target.value)} aria-label="Discipline B">
              {data.disciplines.map((d) => (
                <option key={d} value={d}>{DISCIPLINE_META[d]?.label || d}</option>
              ))}
            </select>
          </div>
        </div>

        {profA && profB && (
          <div className="obs-comparator-grid">
            {/* Discipline A Card */}
            <div className="obs-disc-card">
              <div style={{ display: 'flex', alignItems: 'center', gap: 7, marginBottom: 8 }}>
                <span className="legend-dot" style={{ background: DISCIPLINE_META[discA]?.color || '#666' }} />
                <h3 style={{ margin: 0, fontFamily: 'var(--serif)', fontSize: 18 }}>{profA.label}</h3>
              </div>
              <div className="obs-disc-stats">
                <span><strong>{profA.total_papers.toLocaleString()}</strong> works ({profA.share_of_atlas_pct}%)</span>
                <span>Self-cite: <strong>{profA.self_citation_pct.toFixed(1)}%</strong></span>
                <span>Absent/Sparse in <strong>{profA.conditions_sparse}</strong>/100 conditions</span>
              </div>
              <div style={{ margin: '10px 0' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11.5, marginBottom: 4 }}>
                  <span>Avg Causal Ontology (BPS)</span>
                  <span style={{ fontFamily: 'var(--mono)' }}>
                    {profA.avg_bps
                      ? `B ${profA.avg_bps.bio.toFixed(0)}% · P ${profA.avg_bps.psycho.toFixed(0)}% · S ${profA.avg_bps.social.toFixed(0)}%`
                      : 'No data'}
                  </span>
                </div>
                {profA.avg_bps ? (
                  <div className="meter-track" style={{ height: 9 }}>
                    <div style={{ width: `${profA.avg_bps.bio}%`, background: 'var(--bio)' }} />
                    <div style={{ width: `${profA.avg_bps.psycho}%`, background: 'var(--psycho)' }} />
                    <div style={{ width: `${profA.avg_bps.social}%`, background: 'var(--social)' }} />
                  </div>
                ) : (
                  <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>No extracted papers in this discipline yet.</div>
                )}
              </div>
              <div style={{ fontSize: 12, color: 'var(--ink-secondary)' }}>
                Cites <strong>{DISCIPLINE_META[discB]?.short}</strong>:{' '}
                <strong style={{ fontFamily: 'var(--mono)', color: 'var(--accent)' }}>
                  {shareAB.toFixed(1)}%
                </strong>{' '}
                ({cntAB.toLocaleString()} resolved refs)
              </div>
            </div>

            {/* Discipline B Card */}
            <div className="obs-disc-card">
              <div style={{ display: 'flex', alignItems: 'center', gap: 7, marginBottom: 8 }}>
                <span className="legend-dot" style={{ background: DISCIPLINE_META[discB]?.color || '#666' }} />
                <h3 style={{ margin: 0, fontFamily: 'var(--serif)', fontSize: 18 }}>{profB.label}</h3>
              </div>
              <div className="obs-disc-stats">
                <span><strong>{profB.total_papers.toLocaleString()}</strong> works ({profB.share_of_atlas_pct}%)</span>
                <span>Self-cite: <strong>{profB.self_citation_pct.toFixed(1)}%</strong></span>
                <span>Absent/Sparse in <strong>{profB.conditions_sparse}</strong>/100 conditions</span>
              </div>
              <div style={{ margin: '10px 0' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11.5, marginBottom: 4 }}>
                  <span>Avg Causal Ontology (BPS)</span>
                  <span style={{ fontFamily: 'var(--mono)' }}>
                    {profB.avg_bps
                      ? `B ${profB.avg_bps.bio.toFixed(0)}% · P ${profB.avg_bps.psycho.toFixed(0)}% · S ${profB.avg_bps.social.toFixed(0)}%`
                      : 'No data'}
                  </span>
                </div>
                {profB.avg_bps ? (
                  <div className="meter-track" style={{ height: 9 }}>
                    <div style={{ width: `${profB.avg_bps.bio}%`, background: 'var(--bio)' }} />
                    <div style={{ width: `${profB.avg_bps.psycho}%`, background: 'var(--psycho)' }} />
                    <div style={{ width: `${profB.avg_bps.social}%`, background: 'var(--social)' }} />
                  </div>
                ) : (
                  <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>No extracted papers in this discipline yet.</div>
                )}
              </div>
              <div style={{ fontSize: 12, color: 'var(--ink-secondary)' }}>
                Cites <strong>{DISCIPLINE_META[discA]?.short}</strong>:{' '}
                <strong style={{ fontFamily: 'var(--mono)', color: 'var(--social)' }}>
                  {shareBA.toFixed(1)}%
                </strong>{' '}
                ({cntBA.toLocaleString()} resolved refs)
              </div>
            </div>
          </div>
        )}

        {/* Side-by-Side Live Condition Framing vs. Blind Spots */}
        {selectedCompCondition && (
          <div style={{ marginTop: 16, paddingTop: 14, borderTop: '1px solid var(--border)' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 10, marginBottom: 12 }}>
              <div style={{ fontSize: 13, fontWeight: 600 }}>
                Concrete Interface Example — How Both Fields Frame the Same Condition:
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                <select
                  className="select-field"
                  value={selectedCompCondition.id}
                  onChange={(e) => setCompDiagId(e.target.value)}
                  aria-label="Choose audited condition to compare"
                >
                  {auditedWithPerspectives.map((c) => (
                    <option key={c.id} value={c.id}>
                      {c.name}
                    </option>
                  ))}
                </select>
                <button
                  type="button"
                  className="btn btn-sm"
                  onClick={() => onOpenDossier(selectedCompCondition.id)}
                >
                  Open Hub <ArrowRight size={12} />
                </button>
              </div>
            </div>
            <div className="obs-comparator-grid">
              {[discA, discB].map((dk) => {
                const p = selectedCompCondition.perspectives?.[dk];
                const meta = DISCIPLINE_META[dk];
                return (
                  <div key={dk} className="perspective-card" style={{ margin: 0 }}>
                    <h4>
                      <span className="legend-dot" style={{ background: meta?.color || '#666', marginRight: 6 }} />
                      {meta?.label || dk} on {selectedCompCondition.short_name}
                    </h4>
                    {p ? (
                      <>
                        <p><strong>Primary Framing:</strong> {p.framing}</p>
                        <p><strong>Methods:</strong> {p.methods}</p>
                        <p style={{ color: 'var(--social)' }}><strong>Structural Blind Spots:</strong> {p.blind_spots}</p>
                      </>
                    ) : (
                      <p style={{ color: 'var(--muted)' }}>
                        No dedicated perspective card extracted for {meta?.short || dk} in this condition’s hub yet.
                      </p>
                    )}
                  </div>
                );
              })}
            </div>
          </div>
        )}
      </section>

      {/* SECTION 4: Field-Wide Blind Spots, Siloing & Research Depth Leaderboard */}
      <section className="chart-panel">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 14, flexWrap: 'wrap', marginBottom: 14 }}>
          <div>
            <div className="kv-label">Section 4 · Atlas-Wide Diagnostic Audit</div>
            <h2 className="chart-title" style={{ fontSize: 22 }}>
              Invisible Boundaries, Blind Spots &amp; Research Depth Leaderboard
            </h2>
            <p className="chart-subtitle" style={{ marginBottom: 0 }}>
              Surface the most siloed diagnoses, highest cross-disciplinary framing clashes, starkest WEIRD imbalances,
              and conditions missing philosophical, sociological, or lived-experience research.
            </p>
          </div>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8, alignItems: 'center' }}>
            <div className="search-box" style={{ minWidth: 200 }}>
              <Search size={14} className="search-icon" />
              <input
                className="input-field"
                placeholder="Filter conditions…"
                value={tableQuery}
                onChange={(e) => setTableQuery(e.target.value)}
              />
            </div>
            <select
              className="select-field"
              value={tableSort}
              onChange={(e) => setTableSort(e.target.value as LeaderboardSort)}
            >
              <option value="silo_desc">Most Siloed (Highest Self-Cite)</option>
              <option value="cohesion_desc">Most Cohesive (Highest Cross-Talk)</option>
              <option value="divergence_desc">Highest BPS Framing Divergence</option>
              <option value="weird_desc">Highest WEIRD Institutional Bias</option>
              <option value="blindspots_desc">Most Outside-View Blind Spots</option>
              <option value="depth_desc">Highest Research Depth Score</option>
              <option value="papers_desc">Most Surveyed Papers</option>
            </select>
            <label style={{ display: 'inline-flex', alignItems: 'center', gap: 5, fontSize: 12, color: 'var(--muted)' }}>
              <input
                type="checkbox"
                checked={tableOnlyAudited}
                onChange={(e) => setTableOnlyAudited(e.target.checked)}
              />
              Audited hubs only
            </label>
          </div>
        </div>

        <div style={{ overflowX: 'auto' }}>
          <table className="data-table">
            <thead>
              <tr>
                <th>Condition</th>
                <th>Papers</th>
                <th>Research Depth</th>
                <th>Cohesion / Silo</th>
                <th>Framing Clash</th>
                <th>WEIRD %</th>
                <th>Outside-View Gaps (≤1 work)</th>
                <th></th>
              </tr>
            </thead>
            <tbody>
              {leaderboardRows.slice(0, 60).map((row) => (
                <tr key={row.id} onClick={() => onOpenDossier(row.id)}>
                  <td>
                    <div style={{ fontWeight: 600 }}>{row.name}</div>
                    <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>
                      {CLUSTER_META[row.cluster]?.label || row.cluster} · {STATUS_LABELS[row.status]}
                    </div>
                  </td>
                  <td style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>{row.paper_count}</td>
                  <td style={{ whiteSpace: 'nowrap' }}>
                    {row.research_depth_score != null ? (
                      <span style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
                        <strong style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>
                          {row.research_depth_score.toFixed(1)}
                        </strong>
                        {row.research_depth_tier && (
                          <span className={`depth-pill depth-${row.research_depth_tier.toLowerCase()}`}>
                            {row.research_depth_tier}
                          </span>
                        )}
                      </span>
                    ) : (
                      '—'
                    )}
                  </td>
                  <td style={{ fontFamily: 'var(--mono)', fontSize: 12, whiteSpace: 'nowrap' }}>
                    {row.cohesion != null ? (
                      <>
                        {row.cohesion.toFixed(1)} / <span style={{ color: 'var(--social)' }}>{row.silo_index?.toFixed(0)}%</span>
                      </>
                    ) : (
                      '—'
                    )}
                  </td>
                  <td style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>
                    {row.framing_divergence > 0 ? `${row.framing_divergence.toFixed(1)}` : '—'}
                  </td>
                  <td style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>
                    {row.weird_pct != null ? `${row.weird_pct.toFixed(0)}%` : '—'}
                  </td>
                  <td>
                    {row.missing_outside_views.length > 0 ? (
                      <div className="meta-row">
                        {row.missing_outside_views.map((d) => (
                          <span key={d} className="tag" style={{ fontSize: 10.5, color: 'var(--social)' }}>
                            Sparse {DISCIPLINE_META[d]?.short || d}
                          </span>
                        ))}
                      </div>
                    ) : (
                      <span style={{ fontSize: 11.5, color: 'var(--status-researched)', fontWeight: 600 }}>
                        All 3 outside views represented
                      </span>
                    )}
                  </td>
                  <td>
                    <button
                      type="button"
                      className="btn btn-sm"
                      onClick={(e) => {
                        e.stopPropagation();
                        onOpenDossier(row.id);
                      }}
                    >
                      Open <ArrowRight size={12} />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
