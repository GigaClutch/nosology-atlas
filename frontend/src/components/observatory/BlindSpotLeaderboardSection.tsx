import { useMemo, useState } from 'react';
import { ArrowRight, Search } from 'lucide-react';
import type { ConditionEpistemicRow } from '../../types';
import {
  APPROACH_META,
  APPROACH_ORDER,
  CLUSTER_META,
  STATUS_LABELS,
  getDisciplineMeta,
} from '../../utils/format';

type LeaderboardSort =
  | 'silo_desc'
  | 'cohesion_desc'
  | 'approach_cohesion_desc'
  | 'divergence_desc'
  | 'weird_desc'
  | 'depth_desc'
  | 'papers_desc'
  | 'blindspots_desc';

interface BlindSpotLeaderboardSectionProps {
  conditions: ConditionEpistemicRow[];
  onOpenDossier: (id: string) => void;
}

export function BlindSpotLeaderboardSection({
  conditions,
  onOpenDossier,
}: BlindSpotLeaderboardSectionProps) {
  const [tableQuery, setTableQuery] = useState('');
  const [tableSort, setTableSort] = useState<LeaderboardSort>('silo_desc');
  const [tableOnlyAudited, setTableOnlyAudited] = useState(false);

  const leaderboardRows = useMemo(() => {
    const q = tableQuery.trim().toLowerCase();
    return conditions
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
          case 'approach_cohesion_desc':
            return (b.approach_cohesion ?? -1) - (a.approach_cohesion ?? -1);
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
  }, [conditions, tableQuery, tableSort, tableOnlyAudited]);

  return (
    <section className="chart-panel">
      <div
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'flex-start',
          gap: 14,
          flexWrap: 'wrap',
          marginBottom: 14,
        }}
      >
        <div>
          <div className="kv-label">Section 4 · Atlas-Wide Diagnostic Audit</div>
          <h2 className="chart-title" style={{ fontSize: 22 }}>
            Invisible Boundaries, Blind Spots &amp; Research Depth Leaderboard
          </h2>
          <p className="chart-subtitle" style={{ marginBottom: 0 }}>
            Surface the most siloed diagnoses, highest cross-disciplinary framing clashes, starkest WEIRD imbalances,
            and conditions missing philosophical, social, or lived-experience research across all 4 approaches.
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
            <option value="approach_cohesion_desc">Highest 4-Approach Cross-Talk</option>
            <option value="cohesion_desc">Highest 17-Discipline Cross-Talk</option>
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
              <th>4-Approach Mix (B / P / S / Φ)</th>
              <th>Research Depth</th>
              <th>Cohesion / Silo</th>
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
                <td>
                  <div style={{ display: 'flex', gap: 4, flexWrap: 'nowrap', fontFamily: 'var(--mono)', fontSize: 11 }}>
                    {APPROACH_ORDER.map((ap) => {
                      const cnt = row.approach_counts?.[ap] ?? 0;
                      const meta = APPROACH_META[ap];
                      const shortTag = ap === 'philosophical' ? 'Φ' : meta.short[0];
                      return (
                        <span
                          key={ap}
                          title={`${meta.label}: ${cnt} works`}
                          style={{
                            padding: '1px 5px',
                            borderRadius: 4,
                            border: '1px solid var(--border)',
                            color: cnt > 0 ? meta.color : 'var(--muted)',
                            opacity: cnt > 0 ? 1 : 0.5,
                            fontWeight: cnt > 0 ? 600 : 400,
                          }}
                        >
                          {shortTag}:{cnt}
                        </span>
                      );
                    })}
                  </div>
                </td>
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
                      {row.cohesion.toFixed(1)} /{' '}
                      <span style={{ color: 'var(--social)' }}>{row.silo_index?.toFixed(0)}%</span>
                    </>
                  ) : (
                    '—'
                  )}
                </td>
                <td style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>
                  {row.weird_pct != null ? `${row.weird_pct.toFixed(0)}%` : '—'}
                </td>
                <td>
                  {row.missing_outside_views.length > 0 ? (
                    <div className="meta-row">
                      {row.missing_outside_views.slice(0, 4).map((d) => (
                        <span key={d} className="tag" style={{ fontSize: 10.5, color: 'var(--social)' }}>
                          Sparse {getDisciplineMeta(d).short}
                        </span>
                      ))}
                      {row.missing_outside_views.length > 4 && (
                        <span className="tag" style={{ fontSize: 10.5 }}>
                          +{row.missing_outside_views.length - 4} more
                        </span>
                      )}
                    </div>
                  ) : (
                    <span style={{ fontSize: 11.5, color: 'var(--status-researched)', fontWeight: 600 }}>
                      All outside views represented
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
  );
}
