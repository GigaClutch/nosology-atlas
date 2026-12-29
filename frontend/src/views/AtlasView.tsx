import { useCallback, useMemo, useState } from 'react';
import { ArrowRight, BookOpen, Compass, Eye, GitFork, ListOrdered, Search, Sparkles } from 'lucide-react';
import { fetchShortestPath, isStaticMode } from '../api';
import { GraphCanvas } from '../components/GraphCanvas';
import { InterdisciplinaryView } from '../components/InterdisciplinaryView';
import type { ComorbidityEdge, DiagnosisNode } from '../types';
import { CLUSTER_META, RELATIONSHIP_LABELS, STATUS_LABELS } from '../utils/format';

export type AtlasSurface = 'graph' | 'directory' | 'interdisciplinary';

interface AtlasViewProps {
  diagnoses: DiagnosisNode[];
  edges: ComorbidityEdge[];
  selectedId: string | null;
  theme: 'light' | 'dark';
  initialSurface?: AtlasSurface;
  onSurfaceChange?: (surface: AtlasSurface) => void;
  onSelect: (id: string) => void;
  onOpenDossier: (id: string) => void;
  onRequestResearch: (node: DiagnosisNode) => void;
}

export function AtlasView({
  diagnoses,
  edges,
  selectedId,
  theme,
  initialSurface = 'graph',
  onSurfaceChange,
  onSelect,
  onOpenDossier,
  onRequestResearch,
}: AtlasViewProps) {
  const [localSurface, setLocalSurface] = useState<AtlasSurface>(initialSurface);
  const surface: AtlasSurface = onSurfaceChange ? initialSurface : localSurface;

  const setSurface = useCallback(
    (next: AtlasSurface) => {
      if (onSurfaceChange) {
        onSurfaceChange(next);
      } else {
        setLocalSurface(next);
      }
    },
    [onSurfaceChange]
  );
  const [graphMode, setGraphMode] = useState<'ego' | 'atlas'>('ego');
  const [hops, setHops] = useState<1 | 2>(1);
  const [sizeBy, setSizeBy] = useState<'prevalence' | 'centrality'>('prevalence');
  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState<string>('all');
  const [clusterFilter, setClusterFilter] = useState<string>('all');
  const [minLikelihood, setMinLikelihood] = useState<number>(0);

  const [pathTargetQuery, setPathTargetQuery] = useState('');
  const [pathNodeIds, setPathNodeIds] = useState<string[]>([]);
  const [pathError, setPathError] = useState('');

  const handleGraphSelectNode = useCallback(
    (id: string) => {
      setPathNodeIds([]);
      onSelect(id);
    },
    [onSelect]
  );

  const diagMap = useMemo(() => new Map(diagnoses.map((d) => [d.id, d])), [diagnoses]);

  const filteredDiagnoses = useMemo(() => {
    const q = search.trim().toLowerCase();
    return diagnoses.filter((d) => {
      if (statusFilter === 'researched' && d.research_status !== 'researched') return false;
      if (
        statusFilter !== 'all' &&
        statusFilter !== 'researched' &&
        d.status !== statusFilter
      ) {
        return false;
      }
      if (clusterFilter !== 'all' && d.cluster !== clusterFilter) return false;
      if (q) {
        const hay = `${d.name} ${d.short_name} ${d.aliases.join(' ')} ${d.dsm5_code} ${d.icd11_code} ${d.cluster}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }, [diagnoses, search, statusFilter, clusterFilter]);

  const filteredIdSet = useMemo(() => new Set(filteredDiagnoses.map((d) => d.id)), [filteredDiagnoses]);

  const filteredEdges = useMemo(
    () =>
      edges.filter(
        (e) =>
          e.likelihood_score >= minLikelihood &&
          filteredIdSet.has(e.source_id) &&
          filteredIdSet.has(e.target_id)
      ),
    [edges, minLikelihood, filteredIdSet]
  );

  const activeNode = (selectedId && diagMap.get(selectedId)) || filteredDiagnoses[0] || diagnoses[0] || null;

  const activeEdges = useMemo(() => {
    if (!activeNode) return [];
    return edges
      .filter((e) => e.source_id === activeNode.id || e.target_id === activeNode.id)
      .sort((a, b) => b.likelihood_score - a.likelihood_score);
  }, [edges, activeNode]);

  const handleTracePath = async () => {
    if (!activeNode || !pathTargetQuery.trim()) return;
    setPathError('');
    const q = pathTargetQuery.trim().toLowerCase();
    const match =
      diagnoses.find((d) => d.name.toLowerCase() === q || d.short_name.toLowerCase() === q) ||
      diagnoses.find(
        (d) =>
          d.name.toLowerCase().includes(q) ||
          d.short_name.toLowerCase().includes(q) ||
          d.aliases.some((a) => a.toLowerCase().includes(q))
      );
    if (!match) {
      setPathError(`No condition matched "${pathTargetQuery}".`);
      return;
    }
    const res = await fetchShortestPath(activeNode.id, match.id, edges);
    if (!res.found) {
      setPathError(`No path found between ${activeNode.short_name} and ${match.short_name}.`);
      setPathNodeIds([]);
    } else {
      setPathNodeIds(res.nodes);
      setGraphMode('ego');
    }
  };

  const handleSearchSelect = (value: string) => {
    setSearch(value);
    const q = value.trim().toLowerCase();
    if (!q) return;
    const exact = diagnoses.find(
      (d) => d.name.toLowerCase() === q || d.short_name.toLowerCase() === q
    );
    if (exact) onSelect(exact.id);
  };

  return (
    <div className="atlas-workspace">
      {/* Control Toolbar */}
      <div className="atlas-controls">
        <div className="segmented" role="tablist" aria-label="Explorer display mode">
          <button
            type="button"
            role="tab"
            aria-selected={surface === 'graph'}
            className={surface === 'graph' ? 'active' : ''}
            onClick={() => setSurface('graph')}
          >
            <Compass size={13} style={{ marginRight: 5, verticalAlign: -2 }} />
            Comorbidity Graph
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={surface === 'directory'}
            className={surface === 'directory' ? 'active' : ''}
            onClick={() => setSurface('directory')}
          >
            <ListOrdered size={13} style={{ marginRight: 5, verticalAlign: -2 }} />
            Prevalence Directory ({filteredDiagnoses.length})
          </button>
          <button
            type="button"
            id="tab-interdisciplinary"
            role="tab"
            aria-selected={surface === 'interdisciplinary'}
            className={surface === 'interdisciplinary' ? 'active' : ''}
            onClick={() => setSurface('interdisciplinary')}
          >
            <Eye size={13} style={{ marginRight: 5, verticalAlign: -2 }} />
            Interdisciplinary Observatory
          </button>
        </div>

        {surface !== 'interdisciplinary' && (
          <>
            <div className="search-box">
              <Search size={15} className="search-icon" />
              <input
                id="atlas-search"
                className="input-field"
                list="diagnosis-datalist"
                placeholder="Search diagnosis, code, or alias…"
                value={search}
                onChange={(e) => handleSearchSelect(e.target.value)}
              />
              <datalist id="diagnosis-datalist">
                {diagnoses.map((d) => (
                  <option key={d.id} value={d.name} />
                ))}
              </datalist>
            </div>

            <select
              className="select-field"
              aria-label="Filter by diagnostic status"
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
            >
              <option value="all">All Statuses ({diagnoses.length})</option>
              <option value="core_dsm_icd">DSM-5-TR / ICD-11 Core</option>
              <option value="contested_emerging">Contested / Emerging</option>
              <option value="historical">Historical Constructs</option>
              <option value="researched">Researched Dossiers Only</option>
            </select>

            <select
              className="select-field"
              aria-label="Filter by diagnostic cluster"
              value={clusterFilter}
              onChange={(e) => setClusterFilter(e.target.value)}
            >
              <option value="all">All Clusters</option>
              {Object.entries(CLUSTER_META).map(([k, v]) => (
                <option key={k} value={k}>
                  {v.label}
                </option>
              ))}
            </select>
          </>
        )}

        {surface === 'graph' && (
          <>
            <div className="segmented" aria-label="Graph scope">
              <button
                type="button"
                className={graphMode === 'ego' ? 'active' : ''}
                onClick={() => setGraphMode('ego')}
              >
                Neighborhood
              </button>
              <button
                type="button"
                className={graphMode === 'atlas' ? 'active' : ''}
                onClick={() => setGraphMode('atlas')}
              >
                Full Atlas
              </button>
            </div>

            {graphMode === 'ego' && (
              <select
                className="select-field"
                aria-label="Neighborhood hops"
                value={hops}
                onChange={(e) => setHops(Number(e.target.value) as 1 | 2)}
              >
                <option value={1}>1 hop</option>
                <option value={2}>2 hops</option>
              </select>
            )}

            <select
              className="select-field"
              aria-label="Node sizing metric"
              value={sizeBy}
              onChange={(e) => setSizeBy(e.target.value as 'prevalence' | 'centrality')}
            >
              <option value="prevalence">Size: Prevalence</option>
              <option value="centrality">Size: Comorbidity Hubness</option>
            </select>

            <label style={{ display: 'inline-flex', alignItems: 'center', gap: 6, fontSize: 12, color: 'var(--muted)' }}>
              Min link
              <input
                type="range"
                min={0}
                max={0.85}
                step={0.05}
                value={minLikelihood}
                onChange={(e) => setMinLikelihood(Number(e.target.value))}
                style={{ width: 72 }}
              />
              <span style={{ fontFamily: 'var(--mono)', width: 30 }}>{Math.round(minLikelihood * 100)}%</span>
            </label>
          </>
        )}
      </div>

      {/* Main Workspace: Full-Scroll Interdisciplinary Observatory OR Split Graph/Directory + Inspector */}
      {surface === 'interdisciplinary' ? (
        <div className="obs-scroll-shell">
          <InterdisciplinaryView onOpenDossier={onOpenDossier} onSelectCondition={onSelect} />
        </div>
      ) : (
        <div className="atlas-body">
          <div className="atlas-main">
            {surface === 'graph' ? (
              <>
                <GraphCanvas
                  diagnoses={filteredDiagnoses}
                  edges={filteredEdges}
                  selectedId={activeNode?.id || null}
                  viewMode={graphMode}
                  hops={hops}
                  sizeBy={sizeBy}
                  theme={theme}
                  pathNodeIds={pathNodeIds}
                  onSelectNode={handleGraphSelectNode}
                  onOpenDossier={onOpenDossier}
                />
                <div className="graph-legend-bar">
                  <span style={{ fontWeight: 600, color: 'var(--ink)' }}>Shapes:</span>
                  <span>● Core DSM/ICD</span>
                  <span>◆ Contested / Emerging</span>
                  <span>■ Historical</span>
                  <span style={{ color: 'var(--status-researched)', fontWeight: 600 }}>◎ Researched Ring</span>
                  <span style={{ marginLeft: 'auto', opacity: 0.85 }}>
                    Click a node to inspect · Double-click to open Diagnosis Hub
                  </span>
                </div>
              </>
            ) : (
              <div className="directory-wrap">
                <table className="data-table">
                  <thead>
                    <tr>
                      <th>Rank</th>
                      <th>Condition</th>
                      <th>Status / Cluster</th>
                      <th>Global Prevalence</th>
                      <th>Research Depth</th>
                      <th>Links</th>
                      <th>Dossier</th>
                    </tr>
                  </thead>
                  <tbody>
                    {filteredDiagnoses.map((d) => {
                      const hasPrelim =
                        d.research_status !== 'researched' &&
                        (d.available_docs?.bibliography === 'preliminary' ||
                          d.available_docs?.bibliography === 'ready');
                      return (
                        <tr
                          key={d.id}
                          className={activeNode?.id === d.id ? 'selected' : ''}
                          onClick={() => onSelect(d.id)}
                          onDoubleClick={() => onOpenDossier(d.id)}
                        >
                          <td style={{ fontFamily: 'var(--mono)', color: 'var(--muted)', width: 52 }}>
                            #{d.prevalence_rank}
                          </td>
                          <td>
                            <div style={{ fontWeight: 600, color: 'var(--ink)' }}>{d.name}</div>
                            <div style={{ fontSize: 12, color: 'var(--muted)', marginTop: 2 }}>
                              {d.short_summary.slice(0, 110)}
                              {d.short_summary.length > 110 ? '…' : ''}
                            </div>
                          </td>
                          <td>
                            <div className="meta-row">
                              <span
                                className={`tag ${
                                  d.status === 'core_dsm_icd'
                                    ? 'tag-core'
                                    : d.status === 'contested_emerging'
                                      ? 'tag-contested'
                                      : 'tag-historical'
                                }`}
                              >
                                {STATUS_LABELS[d.status]}
                              </span>
                            </div>
                            <div style={{ fontSize: 11.5, color: 'var(--muted)', marginTop: 4 }}>
                              <span
                                className="legend-dot"
                                style={{ background: CLUSTER_META[d.cluster]?.color || '#666', marginRight: 5 }}
                              />
                              {CLUSTER_META[d.cluster]?.label || d.cluster}
                            </div>
                          </td>
                          <td style={{ fontSize: 12.5, maxWidth: 190 }}>{d.prevalence_display}</td>
                          <td style={{ fontSize: 12, whiteSpace: 'nowrap' }}>
                            {d.research_depth_score != null ? (
                              <div style={{ display: 'flex', flexDirection: 'column', gap: 3 }}>
                                <span style={{ display: 'inline-flex', alignItems: 'center', gap: 5 }}>
                                  <strong style={{ fontFamily: 'var(--mono)' }}>
                                    {d.research_depth_score.toFixed(0)}/100
                                  </strong>
                                  {d.research_depth_tier && (
                                    <span className={`depth-pill depth-${d.research_depth_tier.toLowerCase()}`}>
                                      {d.research_depth_tier}
                                    </span>
                                  )}
                                </span>
                                <span style={{ fontSize: 11, color: 'var(--muted)' }}>
                                  {d.paper_count || 0} works surveyed
                                </span>
                              </div>
                            ) : (
                              <span style={{ color: 'var(--muted)' }}>
                                {d.paper_count ? `${d.paper_count} works` : '—'}
                              </span>
                            )}
                          </td>
                          <td style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>{d.metrics.degree}</td>
                          <td>
                            <button
                              type="button"
                              className="btn btn-sm"
                              onClick={(e) => {
                                e.stopPropagation();
                                onOpenDossier(d.id);
                              }}
                            >
                              {d.research_status === 'researched' ? (
                                <>
                                  Hub ({Math.round(d.audit_score ?? 0)}) <ArrowRight size={12} />
                                </>
                              ) : hasPrelim ? (
                                <>
                                  Sources <ArrowRight size={12} />
                                </>
                              ) : (
                                <>
                                  Open <ArrowRight size={12} />
                                </>
                              )}
                            </button>
                          </td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>
            )}
          </div>

          {/* Right Quick Inspector */}
          {activeNode && (
            <aside className="atlas-inspector" aria-label="Selected diagnosis details">
              <div>
                <div className="meta-row" style={{ marginBottom: 8 }}>
                  <span className="tag tag-mono">Rank #{activeNode.prevalence_rank}</span>
                  <span
                    className={`tag ${
                      activeNode.status === 'core_dsm_icd'
                        ? 'tag-core'
                        : activeNode.status === 'contested_emerging'
                          ? 'tag-contested'
                          : 'tag-historical'
                    }`}
                  >
                    {STATUS_LABELS[activeNode.status]}
                  </span>
                  {activeNode.research_status === 'researched' && (
                    <span className="tag tag-researched">
                      Audited {Math.round(activeNode.audit_score ?? 0)}/100
                    </span>
                  )}
                  {activeNode.research_depth_score != null && (
                    <span className={`depth-pill depth-${(activeNode.research_depth_tier || 'moderate').toLowerCase()}`}>
                      Depth {activeNode.research_depth_score.toFixed(0)} · {activeNode.paper_count || 0} works
                    </span>
                  )}
                  {activeNode.research_status !== 'researched' &&
                    (activeNode.available_docs?.bibliography === 'preliminary' ||
                      activeNode.available_docs?.bibliography === 'ready') && (
                      <span className="tag tag-core">Bibliography &amp; Data Ready</span>
                    )}
                </div>
                <h2 className="inspector-title">{activeNode.name}</h2>
                {activeNode.aliases.length > 0 && (
                  <div style={{ fontSize: 12, color: 'var(--muted)', marginTop: 4 }}>
                    Also known as: {activeNode.aliases.join(' · ')}
                  </div>
                )}
              </div>

              <p className="inspector-summary">{activeNode.short_summary}</p>

              <div className="inspector-actions">
                <button
                  type="button"
                  id="btn-open-dossier"
                  className="btn btn-primary"
                  style={{ flex: 1 }}
                  onClick={() => onOpenDossier(activeNode.id)}
                >
                  <BookOpen size={15} />
                  {activeNode.research_status === 'researched' ? 'Open Executive Hub' : 'Open Diagnosis Page'}
                </button>
                {!isStaticMode() && (
                  <button
                    type="button"
                    id="btn-research-now"
                    className="btn"
                    onClick={() => onRequestResearch(activeNode)}
                  >
                    <Sparkles size={15} />
                    {activeNode.research_status === 'researched' ? 'Re-research' : 'Research Now'}
                  </button>
                )}
              </div>

              <div className="kv-grid">
                <div>
                  <div className="kv-label">Prevalence</div>
                  <div className="kv-value">{activeNode.prevalence_display}</div>
                </div>
                <div>
                  <div className="kv-label">HiTOP Spectrum</div>
                  <div className="kv-value">{activeNode.hitop_spectrum || '—'}</div>
                </div>
                <div>
                  <div className="kv-label">DSM-5-TR</div>
                  <div className="kv-value" style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>
                    {activeNode.dsm5_code || '—'}
                  </div>
                </div>
                <div>
                  <div className="kv-label">ICD-11</div>
                  <div className="kv-value" style={{ fontFamily: 'var(--mono)', fontSize: 12 }}>
                    {activeNode.icd11_code || '—'}
                  </div>
                </div>
              </div>

            {/* Comorbidity Path Tracer */}
            <div style={{ padding: '10px 12px', border: '1px solid var(--border)', borderRadius: 8, background: 'var(--bg)' }}>
              <div className="kv-label" style={{ display: 'flex', alignItems: 'center', gap: 5, marginBottom: 6 }}>
                <GitFork size={12} /> Trace Comorbidity Path From Here
              </div>
              <div style={{ display: 'flex', gap: 6 }}>
                <input
                  className="input-field"
                  style={{ flex: 1, padding: '5px 9px', fontSize: 12.5 }}
                  list="diagnosis-datalist"
                  placeholder="Target condition…"
                  value={pathTargetQuery}
                  onChange={(e) => setPathTargetQuery(e.target.value)}
                  onKeyDown={(e) => e.key === 'Enter' && handleTracePath()}
                />
                <button type="button" className="btn btn-sm" onClick={handleTracePath}>
                  Trace
                </button>
                {pathNodeIds.length > 0 && (
                  <button
                    type="button"
                    className="btn btn-sm"
                    onClick={() => {
                      setPathNodeIds([]);
                      setPathTargetQuery('');
                    }}
                  >
                    Clear
                  </button>
                )}
              </div>
              {pathError && <div style={{ fontSize: 11.5, color: 'var(--grade-d)', marginTop: 6 }}>{pathError}</div>}
              {pathNodeIds.length > 0 && (
                <div style={{ fontSize: 12, marginTop: 8, color: 'var(--ink-secondary)' }}>
                  {pathNodeIds.map((pid, i) => (
                    <span key={pid}>
                      <strong>{diagMap.get(pid)?.short_name || pid}</strong>
                      {i < pathNodeIds.length - 1 ? ' → ' : ''}
                    </span>
                  ))}
                </div>
              )}
            </div>

            {/* Linked Comorbidities */}
            <div className="edge-list-block">
              <h3>Comorbidities &amp; Nosology Links ({activeEdges.length})</h3>
              {activeEdges.map((edge) => {
                const otherId = edge.source_id === activeNode.id ? edge.target_id : edge.source_id;
                const other = diagMap.get(otherId);
                return (
                  <div
                    key={edge.id}
                    className="edge-row"
                    onClick={() => onSelect(otherId)}
                    role="button"
                    tabIndex={0}
                    onKeyDown={(e) => e.key === 'Enter' && onSelect(otherId)}
                  >
                    <div className="edge-row-top">
                      <span className="edge-target-name">{other?.short_name || otherId}</span>
                      <span className="edge-metric">
                        {edge.odds_ratio != null
                          ? `OR ${edge.odds_ratio}`
                          : edge.co_occurrence_pct != null
                            ? `${edge.co_occurrence_pct}%`
                            : `${Math.round(edge.likelihood_score * 100)}%`}
                      </span>
                    </div>
                    <div style={{ fontSize: 11, color: 'var(--muted)' }}>
                      {RELATIONSHIP_LABELS[edge.relationship_type]}
                      {edge.evidence_source === 'literature_verified' && (
                        <span style={{ color: 'var(--status-researched)', fontWeight: 600 }}> · Literature Verified</span>
                      )}
                    </div>
                    {edge.description && <div className="edge-desc">{edge.description}</div>}
                  </div>
                );
              })}
            </div>
          </aside>
        )}
      </div>
      )}
    </div>
  );
}

export default AtlasView;
