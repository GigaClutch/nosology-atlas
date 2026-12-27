import type {
  AtlasPayload,
  ComorbidityEdge,
  DiagnosisNode,
  DossierBundle,
  HealthPayload,
  ResearchDepth,
  ResearchRun,
} from './types';

export const IS_STATIC_MODE = import.meta.env.VITE_STATIC_MODE === 'true';

let cachedStaticAtlas: AtlasPayload | null = null;

async function fetchJson<T>(url: string, init?: RequestInit): Promise<T> {
  const res = await fetch(url, init);
  if (!res.ok) {
    let msg = `Request failed (${res.status})`;
    try {
      const err = await res.json();
      if (err?.detail) msg = String(err.detail);
    } catch {
      // ignore non-JSON errors
    }
    throw new Error(msg);
  }
  return res.json() as Promise<T>;
}

export async function fetchHealth(): Promise<HealthPayload> {
  if (IS_STATIC_MODE) {
    const atlas = await fetchAtlas();
    return {
      status: 'ok',
      static_mode: true,
      llm_provider: 'static',
      llm_configured: false,
      models: { fast: '—', synthesis: '—', audit: '—' },
      defaults: { standard_max_cost_usd: 1.0, deep_max_cost_usd: 3.5 },
      counts: {
        diagnoses: atlas.diagnoses.length,
        researched: atlas.meta.researched_count,
        edges: atlas.edges.length,
      },
    };
  }
  return fetchJson<HealthPayload>('/api/health');
}

export async function fetchAtlas(): Promise<AtlasPayload> {
  if (IS_STATIC_MODE) {
    if (!cachedStaticAtlas) {
      cachedStaticAtlas = await fetchJson<AtlasPayload>('./static-data/atlas.json');
    }
    return cachedStaticAtlas;
  }
  return fetchJson<AtlasPayload>('/api/atlas');
}

export async function fetchDossier(diagnosisId: string, runId?: string): Promise<DossierBundle> {
  if (IS_STATIC_MODE) {
    return fetchJson<DossierBundle>(`./static-data/dossiers/${encodeURIComponent(diagnosisId)}.json`);
  }
  const q = runId ? `?run_id=${encodeURIComponent(runId)}` : '';
  return fetchJson<DossierBundle>(`/api/diagnoses/${encodeURIComponent(diagnosisId)}${q}`);
}

export async function fetchShortestPath(
  sourceId: string,
  targetId: string,
  edgesFallback?: ComorbidityEdge[]
): Promise<{ found: boolean; nodes: string[]; edges: ComorbidityEdge[] }> {
  if (IS_STATIC_MODE && edgesFallback) {
    return clientSideShortestPath(sourceId, targetId, edgesFallback);
  }
  return fetchJson(
    `/api/path?source=${encodeURIComponent(sourceId)}&target=${encodeURIComponent(targetId)}`
  );
}

function clientSideShortestPath(
  sourceId: string,
  targetId: string,
  edges: ComorbidityEdge[]
): { found: boolean; nodes: string[]; edges: ComorbidityEdge[] } {
  const adj = new Map<string, { next: string; edge: ComorbidityEdge }[]>();
  for (const e of edges) {
    if (!adj.has(e.source_id)) adj.set(e.source_id, []);
    if (!adj.has(e.target_id)) adj.set(e.target_id, []);
    adj.get(e.source_id)!.push({ next: e.target_id, edge: e });
    adj.get(e.target_id)!.push({ next: e.source_id, edge: e });
  }
  const visited = new Set<string>([sourceId]);
  const parent = new Map<string, { prev: string; edge: ComorbidityEdge }>();
  const queue: string[] = [sourceId];
  while (queue.length > 0) {
    const curr = queue.shift()!;
    if (curr === targetId) {
      const nodes: string[] = [];
      const pathEdges: ComorbidityEdge[] = [];
      let cur = targetId;
      while (cur !== sourceId) {
        nodes.unshift(cur);
        const step = parent.get(cur)!;
        pathEdges.unshift(step.edge);
        cur = step.prev;
      }
      nodes.unshift(sourceId);
      return { found: true, nodes, edges: pathEdges };
    }
    for (const neighbor of adj.get(curr) || []) {
      if (!visited.has(neighbor.next)) {
        visited.add(neighbor.next);
        parent.set(neighbor.next, { prev: curr, edge: neighbor.edge });
        queue.push(neighbor.next);
      }
    }
  }
  return { found: false, nodes: [], edges: [] };
}

export async function startResearchRun(
  diagnosisId: string,
  opts: {
    depth: ResearchDepth;
    max_cost_usd?: number;
    start_from_stage?: 'discovery' | 'extraction' | 'analysis' | 'synthesis' | 'audit';
  }
): Promise<ResearchRun> {
  const data = await fetchJson<{ run: ResearchRun }>(
    `/api/diagnoses/${encodeURIComponent(diagnosisId)}/research`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(opts),
    }
  );
  return data.run;
}

export async function addDiagnosisViaAgent(
  name: string,
  notes: string
): Promise<{ diagnosis: DiagnosisNode; edges_added: ComorbidityEdge[]; cost_usd: number }> {
  return fetchJson('/api/diagnoses', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name, notes }),
  });
}

export function subscribeRunStream(
  runId: string,
  onEvent: (ev: Record<string, unknown>) => void,
  onError?: () => void
): () => void {
  const es = new EventSource(`/api/runs/${encodeURIComponent(runId)}/stream`);
  es.onmessage = (evt) => {
    try {
      const parsed = JSON.parse(evt.data);
      onEvent(parsed);
      if (parsed.type === 'completed' || parsed.type === 'failed') {
        es.close();
      }
    } catch {
      // ignore malformed frames
    }
  };
  es.onerror = () => {
    if (onError) onError();
  };
  return () => es.close();
}
