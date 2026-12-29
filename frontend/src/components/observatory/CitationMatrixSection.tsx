import { useMemo, useState } from 'react';
import type {
  AggregatedMatrixBlock,
  AsymmetricBoundaryItem,
  InterdisciplinaryAtlasPayload,
} from '../../types';
import {
  APPROACH_META,
  CLUSTER_META,
  STATUS_LABELS,
  getApproachForDiscipline,
  getTaxonomyMeta,
} from '../../utils/format';
import { MetricInfo } from '../MetricInfo';

interface CitationMatrixSectionProps {
  data: InterdisciplinaryAtlasPayload;
  taxonomyLevel: 'approach' | 'discipline';
  onTaxonomyLevelChange: (level: 'approach' | 'discipline') => void;
  onSelectPair: (level: 'approach' | 'discipline', a: string, b: string) => void;
  onOpenDossier: (id: string) => void;
}

export function CitationMatrixSection({
  data,
  taxonomyLevel,
  onTaxonomyLevelChange,
  onSelectPair,
  onOpenDossier,
}: CitationMatrixSectionProps) {
  const [matrixScope, setMatrixScope] = useState<string>('all');
  const [hoveredPair, setHoveredPair] = useState<{ i: number; j: number } | null>(null);

  const hasApproachData = Boolean(data.approach_global_matrix);
  const effectiveLevel: 'approach' | 'discipline' =
    taxonomyLevel === 'approach' && hasApproachData ? 'approach' : 'discipline';

  const activeMatrix: AggregatedMatrixBlock = useMemo(() => {
    const baseGlobal =
      effectiveLevel === 'approach' && data.approach_global_matrix
        ? data.approach_global_matrix
        : data.global_matrix;
    const statusMap =
      effectiveLevel === 'approach' && data.approach_status_matrices
        ? data.approach_status_matrices
        : data.status_matrices;
    const clusterMap =
      effectiveLevel === 'approach' && data.approach_cluster_matrices
        ? data.approach_cluster_matrices
        : data.cluster_matrices;

    if (matrixScope === 'all') return baseGlobal;
    if (matrixScope.startsWith('status:')) {
      const k = matrixScope.slice('status:'.length);
      return statusMap[k] || baseGlobal;
    }
    if (matrixScope.startsWith('cluster:')) {
      const k = matrixScope.slice('cluster:'.length);
      return clusterMap[k] || baseGlobal;
    }
    return baseGlobal;
  }, [data, effectiveLevel, matrixScope]);

  const boundaries: AsymmetricBoundaryItem[] = useMemo(() => {
    if (effectiveLevel === 'approach' && data.approach_asymmetric_boundaries) {
      return data.approach_asymmetric_boundaries;
    }
    return data.asymmetric_boundaries;
  }, [data, effectiveLevel]);

  const isCompact = effectiveLevel === 'discipline' && activeMatrix.disciplines.length > 8;
  const s = data.summary;
  const statusMatricesForSelect =
    effectiveLevel === 'approach' && data.approach_status_matrices
      ? data.approach_status_matrices
      : data.status_matrices;
  const clusterMatricesForSelect =
    effectiveLevel === 'approach' && data.approach_cluster_matrices
      ? data.approach_cluster_matrices
      : data.cluster_matrices;
  const globalMatrixForSelect =
    effectiveLevel === 'approach' && data.approach_global_matrix
      ? data.approach_global_matrix
      : data.global_matrix;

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
          <div className="kv-label">Section 1 · Empirical Citation Walls</div>
          <h2 className="chart-title" style={{ fontSize: 22, display: 'inline-flex', alignItems: 'center', gap: 8 }}>
            {effectiveLevel === 'approach'
              ? 'Global 4×4 Broad Epistemic Approach Matrix'
              : `Global ${activeMatrix.disciplines.length}×${activeMatrix.disciplines.length} Granular Discipline Matrix`}
            <MetricInfo
              metricId="citation_matrix"
              liveContextTitle="Active Matrix Scope"
              liveRows={[
                {
                  label: 'Taxonomy Level',
                  value: effectiveLevel === 'approach' ? '4 Broad Epistemic Approaches' : `${activeMatrix.disciplines.length} Granular Disciplines`,
                },
                { label: 'Resolved Citation Edges', value: activeMatrix.total_edges.toLocaleString() },
                { label: 'Cross-Field Cohesion', value: `${activeMatrix.cohesion.toFixed(1)} / 100` },
                { label: 'Self-Citation Silo Rate', value: `${activeMatrix.silo_index.toFixed(1)}%` },
              ]}
            />
          </h2>
          <p className="chart-subtitle" style={{ marginBottom: 0 }}>
            {effectiveLevel === 'approach'
              ? 'Compare broad Biological, Psychological, Social, and Philosophical research paradigms at a glance — or switch to all 17 granular disciplines to separate Neuroscience from Genetics, Sociology from Anthropology, and Phenomenology from Bioethics.'
              : 'Granular 17-discipline empirical citation shares. Hover any cell to compare both directions simultaneously (A → B vs B → A); click any off-diagonal cell to inspect that pair in the Comparator below.'}
          </p>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: 10, flexWrap: 'wrap' }}>
          {hasApproachData && (
            <div className="segmented" role="tablist" aria-label="Taxonomy resolution">
              <button
                type="button"
                role="tab"
                aria-selected={effectiveLevel === 'approach'}
                className={effectiveLevel === 'approach' ? 'active' : ''}
                onClick={() => {
                  onTaxonomyLevelChange('approach');
                  setHoveredPair(null);
                }}
              >
                4 Broad Approaches
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={effectiveLevel === 'discipline'}
                className={effectiveLevel === 'discipline' ? 'active' : ''}
                onClick={() => {
                  onTaxonomyLevelChange('discipline');
                  setHoveredPair(null);
                }}
              >
                17 Disciplines
              </button>
            </div>
          )}

          <select
            id="obs-matrix-scope"
            className="select-field"
            aria-label="Filter global citation matrix scope"
            value={matrixScope}
            onChange={(e) => setMatrixScope(e.target.value)}
          >
            <option value="all">
              All {s.total_conditions} Conditions ({globalMatrixForSelect.total_edges.toLocaleString()} links)
            </option>
            <optgroup label="By Nosological Status">
              {Object.entries(statusMatricesForSelect).map(([st, mat]) => (
                <option key={st} value={`status:${st}`}>
                  {STATUS_LABELS[st as keyof typeof STATUS_LABELS] || st} ({mat.total_edges.toLocaleString()} links)
                </option>
              ))}
            </optgroup>
            <optgroup label="By Diagnostic Cluster">
              {Object.entries(clusterMatricesForSelect).map(([cl, mat]) => (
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
        <table
          style={{
            width: '100%',
            borderCollapse: 'separate',
            borderSpacing: isCompact ? 2 : 4,
            fontSize: isCompact ? 10.5 : 12,
          }}
        >
          <thead>
            <tr>
              <th style={{ textAlign: 'left', color: 'var(--muted)', padding: '4px 6px', whiteSpace: 'nowrap' }}>
                Citing ↓ / Cited →
              </th>
              {activeMatrix.disciplines.map((d) => {
                const meta = getTaxonomyMeta(d, effectiveLevel);
                return (
                  <th
                    key={d}
                    title={meta.label}
                    style={{
                      textAlign: 'center',
                      color: 'var(--muted)',
                      padding: isCompact ? '4px 3px' : '4px 6px',
                      minWidth: isCompact ? 50 : 108,
                      fontSize: isCompact ? 10 : 12,
                      lineHeight: 1.2,
                    }}
                  >
                    {meta.short}
                  </th>
                );
              })}
              <th style={{ textAlign: 'right', color: 'var(--muted)', padding: '4px 6px', whiteSpace: 'nowrap' }}>
                Self-Cite
              </th>
            </tr>
          </thead>
          <tbody>
            {activeMatrix.disciplines.map((srcKey, i) => {
              const srcMeta = getTaxonomyMeta(srcKey, effectiveLevel);
              const appColor =
                effectiveLevel === 'discipline'
                  ? APPROACH_META[getApproachForDiscipline(srcKey)].color
                  : srcMeta.color;
              return (
                <tr key={srcKey}>
                  <td
                    title={srcMeta.label}
                    style={{
                      fontWeight: 600,
                      padding: isCompact ? '4px 6px' : '7px 8px',
                      whiteSpace: 'nowrap',
                      borderLeft: isCompact ? `3px solid ${appColor}` : undefined,
                    }}
                  >
                    <span className="legend-dot" style={{ background: srcMeta.color, marginRight: 6 }} />
                    {effectiveLevel === 'approach' ? srcMeta.label : srcMeta.short}
                  </td>
                  {activeMatrix.disciplines.map((tgtKey, j) => {
                    const share = activeMatrix.matrix[i]?.[j] ?? 0;
                    const count = activeMatrix.raw_counts[i]?.[j] ?? 0;
                    const isDiag = i === j;
                    const isHover =
                      hoveredPair &&
                      ((hoveredPair.i === i && hoveredPair.j === j) ||
                        (hoveredPair.i === j && hoveredPair.j === i));
                    const alpha = Math.min(0.88, share * 1.15);
                    const bg =
                      count === 0
                        ? 'var(--surface-subtle)'
                        : isDiag
                          ? `color-mix(in srgb, var(--social) ${Math.round(alpha * 100)}%, var(--surface))`
                          : `color-mix(in srgb, var(--accent) ${Math.round(alpha * 100)}%, var(--surface))`;
                    const tgtMeta = getTaxonomyMeta(tgtKey, effectiveLevel);
                    return (
                      <td
                        key={tgtKey}
                        onMouseEnter={() => setHoveredPair({ i, j })}
                        onMouseLeave={() => setHoveredPair(null)}
                        onClick={() => {
                          if (i !== j) {
                            onSelectPair(effectiveLevel, srcKey, tgtKey);
                          }
                        }}
                        style={{
                          background: bg,
                          color: alpha > 0.52 ? '#ffffff' : 'var(--ink)',
                          textAlign: 'center',
                          padding: isCompact ? '5px 3px' : '11px 6px',
                          borderRadius: 4,
                          fontFamily: 'var(--mono)',
                          fontSize: isCompact ? 10 : 12,
                          border: isHover
                            ? '2px solid var(--ink)'
                            : isDiag
                              ? '1px dashed var(--border-strong)'
                              : '1px solid var(--border)',
                          cursor: i !== j ? 'pointer' : 'default',
                        }}
                        title={
                          i !== j
                            ? `${srcMeta.label} → ${tgtMeta.label}: ${(share * 100).toFixed(1)}% (${count.toLocaleString()} refs). Click to compare below.`
                            : `${srcMeta.label} intra-field self-citation: ${(share * 100).toFixed(1)}% (${count.toLocaleString()} refs)`
                        }
                      >
                        {count > 0 ? (isCompact ? `${Math.round(share * 100)}%` : `${(share * 100).toFixed(1)}%`) : '·'}
                      </td>
                    );
                  })}
                  <td
                    style={{
                      fontFamily: 'var(--mono)',
                      fontSize: isCompact ? 10.5 : 11.5,
                      textAlign: 'right',
                      color: 'var(--muted)',
                      padding: '4px 6px',
                    }}
                  >
                    {(activeMatrix.self_citation_rates[srcKey] ?? 0).toFixed(1)}%
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>

      {/* Bidirectional Hover Readout */}
      <div className="obs-hover-bar">
        {hoveredPair ? (
          hoveredPair.i === hoveredPair.j ? (
            <span>
              <strong>{getTaxonomyMeta(activeMatrix.disciplines[hoveredPair.i], effectiveLevel).label}</strong>{' '}
              self-citation rate:{' '}
              <strong>{((activeMatrix.matrix[hoveredPair.i]?.[hoveredPair.j] ?? 0) * 100).toFixed(1)}%</strong> (
              {(activeMatrix.raw_counts[hoveredPair.i]?.[hoveredPair.j] ?? 0).toLocaleString()} intra-field links)
            </span>
          ) : (
            <span>
              <strong>
                {getTaxonomyMeta(activeMatrix.disciplines[hoveredPair.i], effectiveLevel).short} →{' '}
                {getTaxonomyMeta(activeMatrix.disciplines[hoveredPair.j], effectiveLevel).short}:
              </strong>{' '}
              {((activeMatrix.matrix[hoveredPair.i]?.[hoveredPair.j] ?? 0) * 100).toFixed(1)}% (
              {(activeMatrix.raw_counts[hoveredPair.i]?.[hoveredPair.j] ?? 0).toLocaleString()} refs)
              {'  ⇄  '}
              <strong>
                {getTaxonomyMeta(activeMatrix.disciplines[hoveredPair.j], effectiveLevel).short} →{' '}
                {getTaxonomyMeta(activeMatrix.disciplines[hoveredPair.i], effectiveLevel).short}:
              </strong>{' '}
              {((activeMatrix.matrix[hoveredPair.j]?.[hoveredPair.i] ?? 0) * 100).toFixed(1)}% (
              {(activeMatrix.raw_counts[hoveredPair.j]?.[hoveredPair.i] ?? 0).toLocaleString()} refs)
              {' · '}
              <span style={{ color: 'var(--accent)' }}>Click cell to open in Comparator below</span>
            </span>
          )
        ) : (
          <span>
            Tip: Hover any cell to inspect bidirectional citation asymmetry, or click any off-diagonal cell to load that{' '}
            {effectiveLevel === 'approach' ? 'approach' : 'discipline'} pair into the Outside-View Comparator below.
          </span>
        )}
      </div>

      {/* Asymmetric Boundary Detector Cards */}
      {boundaries.length > 0 && (
        <div style={{ marginTop: 22 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 10, flexWrap: 'wrap' }}>
            <h3 className="chart-title" style={{ fontSize: 17, margin: 0 }}>
              Asymmetric Boundary Detector — Starkest One-Way{' '}
              {effectiveLevel === 'approach' ? 'Approach' : 'Discipline'} Citation Walls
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
            {boundaries.slice(0, 6).map((wall) => {
              const srcMeta = getTaxonomyMeta(wall.citing_discipline, effectiveLevel);
              const tgtMeta = getTaxonomyMeta(wall.cited_discipline, effectiveLevel);
              return (
                <article key={`${wall.citing_discipline}-${wall.cited_discipline}`} className="obs-wall-card">
                  <div
                    style={{
                      display: 'flex',
                      justifyContent: 'space-between',
                      alignItems: 'baseline',
                      gap: 8,
                      marginBottom: 8,
                    }}
                  >
                    <div style={{ fontWeight: 700, fontSize: 13.5 }}>
                      <span className="legend-dot" style={{ background: srcMeta.color, marginRight: 5 }} />
                      {srcMeta.short} → {tgtMeta.short}
                    </div>
                    <span className="tag" style={{ color: 'var(--social)', fontWeight: 700, fontFamily: 'var(--mono)' }}>
                      +{wall.asymmetry_gap_pp.toFixed(1)}pp (
                      {wall.asymmetry_ratio >= 50 ? '>50×' : `${wall.asymmetry_ratio}×`})
                    </span>
                  </div>

                  <div style={{ display: 'flex', flexDirection: 'column', gap: 6, marginBottom: 10 }}>
                    <div>
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11.5, marginBottom: 2 }}>
                        <span>
                          {srcMeta.short} cites {tgtMeta.short}
                        </span>
                        <strong style={{ fontFamily: 'var(--mono)' }}>
                          {wall.citing_to_cited_pct.toFixed(1)}% ({wall.citing_to_cited_count.toLocaleString()})
                        </strong>
                      </div>
                      <div className="meter-track" style={{ height: 7 }}>
                        <div
                          style={{
                            width: `${Math.min(100, wall.citing_to_cited_pct * 2)}%`,
                            background: 'var(--accent)',
                          }}
                        />
                      </div>
                    </div>
                    <div>
                      <div
                        style={{
                          display: 'flex',
                          justifyContent: 'space-between',
                          fontSize: 11.5,
                          marginBottom: 2,
                          color: 'var(--muted)',
                        }}
                      >
                        <span>
                          {tgtMeta.short} cites {srcMeta.short}
                        </span>
                        <strong style={{ fontFamily: 'var(--mono)' }}>
                          {wall.cited_to_citing_pct.toFixed(1)}% ({wall.cited_to_citing_count.toLocaleString()})
                        </strong>
                      </div>
                      <div className="meter-track" style={{ height: 7 }}>
                        <div
                          style={{
                            width: `${Math.min(100, wall.cited_to_citing_pct * 2)}%`,
                            background: 'var(--social)',
                          }}
                        />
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
  );
}
