import type {
  AnalysisPagePayload,
  AnyPagePayload,
  AtlasPayload,
  AuditPagePayload,
  BibliographyPagePayload,
  ComorbidityEdge,
  DiagnosisNode,
  DocType,
  HealthPayload,
  InterdisciplinaryAtlasPayload,
  MainPagePayload,
  ManifestBundle,
  ReaderLevel,
  ResearchDepth,
  ResearchRun,
  TierPagePayload,
} from './types';

export const IS_STATIC_BUILD = import.meta.env.VITE_STATIC_MODE === 'true';

const BACKEND_URL_KEY = 'nosology-live-backend-url';

export function getLiveBackendUrl(): string {
  try {
    return (localStorage.getItem(BACKEND_URL_KEY) || '').trim().replace(/\/+$/, '');
  } catch {
    return '';
  }
}

export function setLiveBackendUrl(url: string): void {
  const cleaned = url.trim().replace(/\/+$/, '');
  try {
    if (cleaned) {
      localStorage.setItem(BACKEND_URL_KEY, cleaned);
    } else {
      localStorage.removeItem(BACKEND_URL_KEY);
    }
  } catch {
    // ignore storage errors
  }
}

/** True when reading static JSON bundles (static build with no custom live backend configured). */
export function isStaticMode(): boolean {
  return IS_STATIC_BUILD && !getLiveBackendUrl();
}

export const IS_STATIC_MODE = IS_STATIC_BUILD;

function apiBase(): string {
  return IS_STATIC_BUILD ? getLiveBackendUrl() : '';
}

let cachedStaticAtlas: AtlasPayload | null = null;
let cachedStaticInterdisciplinary: InterdisciplinaryAtlasPayload | null = null;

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
  if (isStaticMode()) {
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
        preliminary: atlas.meta.preliminary_count ?? 0,
        edges: atlas.edges.length,
      },
    };
  }
  return fetchJson<HealthPayload>(`${apiBase()}/api/health`);
}

export async function fetchAtlas(): Promise<AtlasPayload> {
  if (isStaticMode()) {
    if (!cachedStaticAtlas) {
      cachedStaticAtlas = await fetchJson<AtlasPayload>('./static-data/atlas.json');
    }
    return cachedStaticAtlas;
  }
  return fetchJson<AtlasPayload>(`${apiBase()}/api/atlas`);
}

export async function fetchInterdisciplinaryAtlas(): Promise<InterdisciplinaryAtlasPayload> {
  if (isStaticMode()) {
    if (!cachedStaticInterdisciplinary) {
      cachedStaticInterdisciplinary = await fetchJson<InterdisciplinaryAtlasPayload>(
        './static-data/interdisciplinary.json'
      );
    }
    return cachedStaticInterdisciplinary;
  }
  return fetchJson<InterdisciplinaryAtlasPayload>(`${apiBase()}/api/interdisciplinary`);
}

export async function fetchDiagnosisManifest(diagnosisId: string): Promise<ManifestBundle> {
  if (isStaticMode()) {
    return fetchJson<ManifestBundle>(
      `./static-data/dossiers/${encodeURIComponent(diagnosisId)}/manifest.json`
    );
  }
  return fetchJson<ManifestBundle>(
    `${apiBase()}/api/diagnoses/${encodeURIComponent(diagnosisId)}/manifest`
  );
}

export async function fetchDiagnosisPage(
  diagnosisId: string,
  pageType: DocType
): Promise<AnyPagePayload> {
  if (!isStaticMode()) {
    return fetchJson<AnyPagePayload>(
      `${apiBase()}/api/diagnoses/${encodeURIComponent(diagnosisId)}/pages/${encodeURIComponent(pageType)}`
    );
  }

  // Static mode: check manifest first so ungenerated tiers/pages never emit browser 404 console noise
  const slug = encodeURIComponent(diagnosisId);
  const mf = await fetchDiagnosisManifest(diagnosisId);
  const docEntry = mf.manifest.documents?.[pageType];
  const shouldFetchPage =
    pageType === 'main' ||
    (docEntry && docEntry.status !== 'not_generated');

  if (shouldFetchPage) {
    const res = await fetch(`./static-data/dossiers/${slug}/${encodeURIComponent(pageType)}.json`);
    if (res.ok) {
      return (await res.json()) as AnyPagePayload;
    }
  }
  if (pageType === 'main') {
    const empty: MainPagePayload = {
      page_type: 'main',
      diagnosis: mf.diagnosis,
      manifest: mf.manifest,
      status: 'not_generated',
      hub: null,
      raw_md: '',
      edges: mf.edges,
      citations_index: {},
      audit_base: null,
      runs: mf.runs,
    };
    return empty;
  }
  if (pageType === 'bibliography') {
    const empty: BibliographyPagePayload = {
      page_type: 'bibliography',
      diagnosis: mf.diagnosis,
      manifest: mf.manifest,
      status: 'not_generated',
      papers: [],
      extractions: [],
      raw_md: '',
      citations_index: {},
    };
    return empty;
  }
  if (pageType === 'analysis') {
    const empty: AnalysisPagePayload = {
      page_type: 'analysis',
      diagnosis: mf.diagnosis,
      manifest: mf.manifest,
      status: 'not_generated',
      preliminary: false,
      analysis: null,
      edges: mf.edges,
      raw_md: '',
    };
    return empty;
  }
  if (pageType === 'audit') {
    const empty: AuditPagePayload = {
      page_type: 'audit',
      diagnosis: mf.diagnosis,
      manifest: mf.manifest,
      status: 'not_generated',
      scoped_audit: null,
      runs: mf.runs,
    };
    return empty;
  }
  const emptyTier: TierPagePayload = {
    page_type: pageType,
    tier: pageType,
    diagnosis: mf.diagnosis,
    manifest: mf.manifest,
    status: 'not_generated',
    report: null,
    raw_md: '',
    citations_index: {},
    audit: null,
  };
  return emptyTier;
}

export async function fetchShortestPath(
  sourceId: string,
  targetId: string,
  edgesFallback?: ComorbidityEdge[]
): Promise<{ found: boolean; nodes: string[]; edges: ComorbidityEdge[] }> {
  if (isStaticMode() && edgesFallback) {
    return clientSideShortestPath(sourceId, targetId, edgesFallback);
  }
  return fetchJson(
    `${apiBase()}/api/path?source=${encodeURIComponent(sourceId)}&target=${encodeURIComponent(targetId)}`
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
    include_tiers?: boolean;
  }
): Promise<ResearchRun> {
  const data = await fetchJson<{ run: ResearchRun }>(
    `${apiBase()}/api/diagnoses/${encodeURIComponent(diagnosisId)}/research`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(opts),
    }
  );
  return data.run;
}

export async function startTierGeneration(
  diagnosisId: string,
  tier: ReaderLevel,
  maxCostUsd?: number
): Promise<ResearchRun> {
  const data = await fetchJson<{ run: ResearchRun }>(
    `${apiBase()}/api/diagnoses/${encodeURIComponent(diagnosisId)}/tiers/${encodeURIComponent(tier)}`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(maxCostUsd ? { max_cost_usd: maxCostUsd } : {}),
    }
  );
  return data.run;
}

export async function refreshDiagnosisPages(
  diagnosisId: string,
  target: 'all_stale' | 'analysis' | 'main' | 'novice' | 'intermediate' | 'expert' | 'audit'
): Promise<{ run?: ResearchRun; refreshed?: string[] }> {
  return fetchJson<{ run?: ResearchRun; refreshed?: string[] }>(
    `${apiBase()}/api/diagnoses/${encodeURIComponent(diagnosisId)}/refresh`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ target }),
    }
  );
}

export async function addDiagnosisViaAgent(
  name: string,
  notes: string
): Promise<{ diagnosis: DiagnosisNode; edges_added: ComorbidityEdge[]; cost_usd: number }> {
  return fetchJson(`${apiBase()}/api/diagnoses`, {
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
  const es = new EventSource(`${apiBase()}/api/runs/${encodeURIComponent(runId)}/stream`);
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
