import { useEffect, useRef } from 'react';
import cytoscape, { type Core, type ElementDefinition } from 'cytoscape';
import type { ComorbidityEdge, DiagnosisNode } from '../types';
import { CLUSTER_META } from '../utils/format';

interface GraphCanvasProps {
  diagnoses: DiagnosisNode[];
  edges: ComorbidityEdge[];
  selectedId: string | null;
  viewMode: 'ego' | 'atlas';
  hops: 1 | 2;
  sizeBy: 'prevalence' | 'centrality';
  theme: 'light' | 'dark';
  pathNodeIds: string[];
  onSelectNode: (id: string) => void;
  onOpenDossier: (id: string) => void;
}

export function GraphCanvas({
  diagnoses,
  edges,
  selectedId,
  viewMode,
  hops,
  sizeBy,
  theme,
  pathNodeIds,
  onSelectNode,
  onOpenDossier,
}: GraphCanvasProps) {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const cyRef = useRef<Core | null>(null);
  const onSelectNodeRef = useRef(onSelectNode);
  const onOpenDossierRef = useRef(onOpenDossier);

  useEffect(() => {
    onSelectNodeRef.current = onSelectNode;
    onOpenDossierRef.current = onOpenDossier;
  }, [onSelectNode, onOpenDossier]);

  useEffect(() => {
    if (!containerRef.current) return;

    const diagMap = new Map(diagnoses.map((d) => [d.id, d]));

    // Determine visible node subset (ego neighborhood vs full filtered atlas)
    let visibleIds = new Set<string>();
    if (viewMode === 'ego' && selectedId && diagMap.has(selectedId)) {
      visibleIds.add(selectedId);
      let frontier = new Set<string>([selectedId]);
      for (let h = 0; h < hops; h++) {
        const next = new Set<string>();
        for (const e of edges) {
          if (frontier.has(e.source_id) && diagMap.has(e.target_id)) {
            visibleIds.add(e.target_id);
            next.add(e.target_id);
          }
          if (frontier.has(e.target_id) && diagMap.has(e.source_id)) {
            visibleIds.add(e.source_id);
            next.add(e.source_id);
          }
        }
        frontier = next;
      }
      for (const pid of pathNodeIds) {
        if (diagMap.has(pid)) visibleIds.add(pid);
      }
    } else {
      visibleIds = new Set(diagnoses.map((d) => d.id));
    }

    const pathSet = new Set(pathNodeIds);
    const pathEdgePairs = new Set<string>();
    for (let i = 0; i < pathNodeIds.length - 1; i++) {
      pathEdgePairs.add([pathNodeIds[i], pathNodeIds[i + 1]].sort().join('|'));
    }

    const elements: ElementDefinition[] = [];
    for (const id of visibleIds) {
      const d = diagMap.get(id)!;
      const clusterColor = CLUSTER_META[d.cluster]?.color || '#5d6b7d';

      let size = 28;
      if (sizeBy === 'prevalence') {
        const p = d.prevalence_12m_pct ?? (d.prevalence_lifetime_pct ? d.prevalence_lifetime_pct * 0.45 : 0.6);
        size = Math.round(20 + Math.min(34, Math.sqrt(Math.max(0.05, p)) * 11));
      } else {
        size = Math.round(20 + Math.min(36, d.metrics.degree * 1.45 + d.metrics.betweenness * 35));
      }

      elements.push({
        data: {
          id: d.id,
          label: d.short_name,
          color: clusterColor,
          size,
          status: d.status,
          researched: d.research_status === 'researched' ? 'yes' : 'no',
          selectedFlag: d.id === selectedId ? 'yes' : 'no',
          inPath: pathSet.has(d.id) ? 'yes' : 'no',
        },
      });
    }

    for (const e of edges) {
      if (!visibleIds.has(e.source_id) || !visibleIds.has(e.target_id)) continue;
      const pairKey = [e.source_id, e.target_id].sort().join('|');
      const inPath = pathEdgePairs.has(pairKey);
      elements.push({
        data: {
          id: e.id,
          source: e.source_id,
          target: e.target_id,
          relType: e.relationship_type,
          likelihood: e.likelihood_score,
          width: Math.max(1.2, e.likelihood_score * 4.4),
          verified: e.evidence_source === 'literature_verified' ? 'yes' : 'no',
          inPath: inPath ? 'yes' : 'no',
          edgeLabel:
            e.odds_ratio != null
              ? `OR ${e.odds_ratio}`
              : e.co_occurrence_pct != null
                ? `${e.co_occurrence_pct}%`
                : '',
        },
      });
    }

    const inkColor = theme === 'dark' ? '#ecebe6' : '#1a1c20';
    const labelBg = theme === 'dark' ? '#14171d' : '#faf9f5';
    const edgeBase = theme === 'dark' ? '#4a5366' : '#b2b6be';
    const accent = theme === 'dark' ? '#6ea1dc' : '#27548a';
    const researchedRing = theme === 'dark' ? '#5eb090' : '#2f7a5c';

    if (cyRef.current) {
      cyRef.current.destroy();
    }

    const cy = cytoscape({
      container: containerRef.current,
      elements,
      minZoom: 0.25,
      maxZoom: 2.6,
      wheelSensitivity: 0.22,
      style: [
        {
          selector: 'node',
          style: {
            'background-color': 'data(color)',
            width: 'data(size)',
            height: 'data(size)',
            label: 'data(label)',
            color: inkColor,
            'font-family': 'Public Sans, system-ui, sans-serif',
            'font-size': viewMode === 'ego' ? 11.5 : 9.5,
            'font-weight': 500,
            'text-valign': 'bottom',
            'text-margin-y': 5,
            'text-background-color': labelBg,
            'text-background-opacity': 0.84,
            'text-background-padding': '2px',
            'text-background-shape': 'roundrectangle',
            'border-width': 1.5,
            'border-color': theme === 'dark' ? '#252a35' : '#ffffff',
          },
        },
        {
          selector: 'node[status = "contested_emerging"]',
          style: {
            shape: 'diamond',
            'border-style': 'dashed',
            'border-width': 2.2,
            'border-color': theme === 'dark' ? '#e3b052' : '#9c6c18',
          },
        },
        {
          selector: 'node[status = "historical"]',
          style: {
            shape: 'round-rectangle',
            'border-style': 'dotted',
            'border-width': 2,
            'border-color': theme === 'dark' ? '#a69888' : '#6e5e50',
          },
        },
        {
          selector: 'node[researched = "yes"]',
          style: {
            'border-width': 3.5,
            'border-color': researchedRing,
            'border-style': 'solid',
          },
        },
        {
          selector: 'node[selectedFlag = "yes"]',
          style: {
            'border-width': 4,
            'border-color': accent,
            'font-weight': 700,
            'font-size': 13,
            'z-index': 30,
          },
        },
        {
          selector: 'node[inPath = "yes"]',
          style: {
            'border-width': 4,
            'border-color': '#c85a3a',
            'z-index': 25,
          },
        },
        {
          selector: 'edge',
          style: {
            width: 'data(width)',
            'line-color': edgeBase,
            'curve-style': 'bezier',
            opacity: viewMode === 'ego' ? 0.72 : 0.34,
            label: viewMode === 'ego' && hops === 1 ? 'data(edgeLabel)' : '',
            'font-size': 9,
            'font-family': 'JetBrains Mono, monospace',
            color: theme === 'dark' ? '#a4acb9' : '#555c68',
            'text-background-color': labelBg,
            'text-background-opacity': 0.85,
            'text-background-padding': '1px',
          },
        },
        {
          selector: 'edge[relType = "SYMPTOM_OVERLAP"], edge[relType = "DIFFERENTIAL_BOUNDARY"]',
          style: {
            'line-style': 'dotted',
          },
        },
        {
          selector: 'edge[relType = "HISTORICAL_PREDECESSOR"]',
          style: {
            'line-style': 'dashed',
            'target-arrow-shape': 'triangle',
            'target-arrow-color': edgeBase,
            'arrow-scale': 0.85,
          },
        },
        {
          selector: 'edge[verified = "yes"]',
          style: {
            'line-color': researchedRing,
            opacity: 0.85,
          },
        },
        {
          selector: 'edge[inPath = "yes"]',
          style: {
            'line-color': '#c85a3a',
            width: 4.5,
            opacity: 0.96,
            'z-index': 20,
          },
        },
      ],
      layout:
        viewMode === 'ego' && selectedId
          ? {
              name: 'concentric',
              animate: false,
              padding: 48,
              minNodeSpacing: 46,
              concentric: (n: { id: () => string; degree: () => number }) => {
                if (n.id() === selectedId) return 100;
                return 30 + n.degree();
              },
              levelWidth: () => 25,
            }
          : {
              name: 'cose',
              animate: false,
              padding: 40,
              nodeRepulsion: () => 9000,
              idealEdgeLength: () => 95,
              gravity: 0.3,
              numIter: 450,
            },
    });

    cy.on('tap', 'node', (evt) => {
      onSelectNodeRef.current(evt.target.id());
    });

    cy.on('dbltap', 'node', (evt) => {
      onOpenDossierRef.current(evt.target.id());
    });

    cyRef.current = cy;

    return () => {
      cy.destroy();
      cyRef.current = null;
    };
  }, [diagnoses, edges, selectedId, viewMode, hops, sizeBy, theme, pathNodeIds]);

  return (
    <div style={{ position: 'relative', flex: 1, display: 'flex', minHeight: 0 }}>
      <div ref={containerRef} className="cy-container" aria-label="Interactive psychiatric comorbidity graph" />
      <div className="graph-overlay-controls">
        <button
          type="button"
          className="btn btn-sm"
          onClick={() => cyRef.current?.fit(undefined, 36)}
          title="Fit graph to view"
        >
          Fit view
        </button>
        <button
          type="button"
          className="btn btn-sm"
          onClick={() => cyRef.current?.zoom({ level: (cyRef.current?.zoom() || 1) * 1.22, renderedPosition: { x: 250, y: 200 } })}
          title="Zoom in"
        >
          +
        </button>
        <button
          type="button"
          className="btn btn-sm"
          onClick={() => cyRef.current?.zoom({ level: (cyRef.current?.zoom() || 1) * 0.82, renderedPosition: { x: 250, y: 200 } })}
          title="Zoom out"
        >
          −
        </button>
      </div>
    </div>
  );
}
