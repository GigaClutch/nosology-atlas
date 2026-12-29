import { useMemo, useState } from 'react';
import { ArrowRight } from 'lucide-react';
import type { ConditionEpistemicRow } from '../../types';
import { CLUSTER_META, STATUS_LABELS } from '../../utils/format';

type AxisKey =
  | 'approach_cohesion'
  | 'cohesion'
  | 'controversy_index'
  | 'validity_index'
  | 'bps_bio'
  | 'framing_divergence'
  | 'weird_pct'
  | 'research_depth_score';

const AXIS_OPTIONS: { key: AxisKey; label: string; unit: string }[] = [
  { key: 'approach_cohesion', label: 'Cross-Approach Cohesion (4 Approaches)', unit: '/100' },
  { key: 'cohesion', label: 'Granular Discipline Cohesion (17 Fields)', unit: '/100' },
  { key: 'controversy_index', label: 'Controversy & Debate Index', unit: '/100' },
  { key: 'validity_index', label: 'Construct Validity Index', unit: '/100' },
  { key: 'bps_bio', label: 'Biological Causal Weight', unit: '%' },
  { key: 'framing_divergence', label: 'BPS Framing Divergence', unit: '/100' },
  { key: 'weird_pct', label: 'WEIRD Institutional Share', unit: '%' },
  { key: 'research_depth_score', label: 'Research Depth Score', unit: '/100' },
];

interface EpistemicScatterSectionProps {
  conditions: ConditionEpistemicRow[];
  onOpenDossier: (id: string) => void;
}

export function EpistemicScatterSection({ conditions, onOpenDossier }: EpistemicScatterSectionProps) {
  const [xAxis, setXAxis] = useState<AxisKey>('cohesion');
  const [yAxis, setYAxis] = useState<AxisKey>('controversy_index');
  const [scatterFilter, setScatterFilter] = useState<string>('all');
  const [hoveredPoint, setHoveredPoint] = useState<ConditionEpistemicRow | null>(null);

  const scatterPoints = useMemo(() => {
    return conditions.filter((c) => {
      if (scatterFilter === 'audited' && !c.is_audited) return false;
      if (scatterFilter === 'core_dsm_icd' && c.status !== 'core_dsm_icd') return false;
      if (scatterFilter === 'contested_emerging' && c.status !== 'contested_emerging') return false;
      if (scatterFilter === 'historical' && c.status !== 'historical') return false;
      const xv = c[xAxis];
      const yv = c[yAxis];
      return xv != null && yv != null && Number.isFinite(xv) && Number.isFinite(yv);
    });
  }, [conditions, xAxis, yAxis, scatterFilter]);

  const xMeta = AXIS_OPTIONS.find((a) => a.key === xAxis) || AXIS_OPTIONS[0];
  const yMeta = AXIS_OPTIONS.find((a) => a.key === yAxis) || AXIS_OPTIONS[2];

  return (
    <section className="chart-panel">
      <div
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'flex-start',
          gap: 16,
          flexWrap: 'wrap',
          marginBottom: 12,
        }}
      >
        <div>
          <div className="kv-label">Section 2 · Atlas-Wide Epistemic Positioning</div>
          <h2 className="chart-title" style={{ fontSize: 22 }}>
            Interactive 2D Epistemic Landscape ({scatterPoints.length} Conditions)
          </h2>
          <p className="chart-subtitle" style={{ marginBottom: 0 }}>
            Plot any two meta-research dimensions across the entire atlas. Shapes encode diagnostic status (● Core, ◆
            Contested, ■ Historical); click any point to open its Diagnosis Hub.
          </p>
        </div>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
          <button
            type="button"
            className="btn btn-sm"
            onClick={() => {
              setXAxis('approach_cohesion');
              setYAxis('controversy_index');
            }}
          >
            Preset: Approach Silos vs. Contested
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
              <option key={a.key} value={a.key}>
                {a.label}
              </option>
            ))}
          </select>
        </label>
        <label style={{ display: 'inline-flex', alignItems: 'center', gap: 6, fontSize: 12, color: 'var(--muted)' }}>
          Y-Axis:
          <select className="select-field" value={yAxis} onChange={(e) => setYAxis(e.target.value as AxisKey)}>
            {AXIS_OPTIONS.map((a) => (
              <option key={a.key} value={a.key}>
                {a.label}
              </option>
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
            {[0, 25, 50, 75, 100].map((tick) => {
              const x = 62 + (tick / 100) * 645;
              const y = 322 - (tick / 100) * 290;
              return (
                <g key={tick}>
                  <line
                    x1={x}
                    y1={32}
                    x2={x}
                    y2={322}
                    stroke="var(--border)"
                    strokeDasharray={tick === 50 ? '4 4' : '2 3'}
                  />
                  <text x={x} y={338} textAnchor="middle" fontSize={10.5} fill="var(--muted)" fontFamily="var(--mono)">
                    {tick}
                  </text>
                  <line
                    x1={62}
                    y1={y}
                    x2={707}
                    y2={y}
                    stroke="var(--border)"
                    strokeDasharray={tick === 50 ? '4 4' : '2 3'}
                  />
                  <text x={52} y={y + 4} textAnchor="end" fontSize={10.5} fill="var(--muted)" fontFamily="var(--mono)">
                    {tick}
                  </text>
                </g>
              );
            })}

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
              <h4 style={{ fontFamily: 'var(--serif)', fontSize: 18, margin: '0 0 6px' }}>{hoveredPoint.name}</h4>
              <div style={{ fontSize: 12, color: 'var(--muted)', marginBottom: 10 }}>
                {CLUSTER_META[hoveredPoint.cluster]?.label || hoveredPoint.cluster} · {hoveredPoint.paper_count} works
              </div>
              <div className="obs-inspector-stats">
                <div>
                  <span>{xMeta.label}</span>
                  <strong>{hoveredPoint[xAxis] ?? '—'}</strong>
                </div>
                <div>
                  <span>{yMeta.label}</span>
                  <strong>{hoveredPoint[yAxis] ?? '—'}</strong>
                </div>
                <div>
                  <span>Research Depth</span>
                  <strong>{hoveredPoint.research_depth_score?.toFixed(1) ?? '—'}/100</strong>
                </div>
                <div>
                  <span>WEIRD Share</span>
                  <strong>{hoveredPoint.weird_pct != null ? `${hoveredPoint.weird_pct}%` : '—'}</strong>
                </div>
                <div>
                  <span>Framing Divergence</span>
                  <strong>{hoveredPoint.framing_divergence.toFixed(1)}/100</strong>
                </div>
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
  );
}
