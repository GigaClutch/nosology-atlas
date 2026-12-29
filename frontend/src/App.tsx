import { lazy, Suspense, useCallback, useEffect, useState } from 'react';
import { Moon, Plug, Plus, Sun, X } from 'lucide-react';
import {
  fetchAtlas,
  fetchHealth,
  getLiveBackendUrl,
  IS_STATIC_BUILD,
  isStaticMode,
  setLiveBackendUrl,
  startResearchRun,
  startTierGeneration,
} from './api';
import { AddDiagnosisModal } from './components/AddDiagnosisModal';
import { ResearchModal } from './components/ResearchModal';
import type {
  AtlasPayload,
  DiagnosisNode,
  DocType,
  HealthPayload,
  ReaderLevel,
  ResearchDepth,
  ResearchRun,
} from './types';
import { DossierView } from './views/DossierView';

const AtlasView = lazy(() => import('./views/AtlasView'));

const VALID_PAGES = new Set<DocType>([
  'main',
  'bibliography',
  'analysis',
  'novice',
  'intermediate',
  'expert',
  'audit',
]);

interface ParsedRoute {
  view: 'atlas' | 'dossier';
  atlasSurface: 'graph' | 'directory' | 'interdisciplinary';
  diagnosisId: string | null;
  page: DocType;
  citePaperId: string | null;
}

function parseHashRoute(): ParsedRoute {
  const raw = window.location.hash.replace(/^#\/?/, '');
  const [pathPart, queryPart = ''] = raw.split('?');
  const params = new URLSearchParams(queryPart);
  const citePaperId = params.get('cite');

  if (pathPart.startsWith('diagnosis/')) {
    const rest = pathPart.slice('diagnosis/'.length);
    const segments = rest.split('/').filter(Boolean);
    const id = segments[0] ? decodeURIComponent(segments[0]) : null;
    const rawPage = segments[1] ? (decodeURIComponent(segments[1]) as DocType) : 'main';
    const page: DocType = VALID_PAGES.has(rawPage) ? rawPage : 'main';
    if (id) {
      return { view: 'dossier', atlasSurface: 'graph', diagnosisId: id, page, citePaperId };
    }
  }
  if (pathPart === 'interdisciplinary' || pathPart.startsWith('interdisciplinary/')) {
    return { view: 'atlas', atlasSurface: 'interdisciplinary', diagnosisId: null, page: 'main', citePaperId: null };
  }
  if (pathPart === 'directory') {
    return { view: 'atlas', atlasSurface: 'directory', diagnosisId: null, page: 'main', citePaperId: null };
  }
  return { view: 'atlas', atlasSurface: 'graph', diagnosisId: null, page: 'main', citePaperId: null };
}

function buildDossierHash(id: string, page: DocType = 'main', cite?: string | null): string {
  const slug = encodeURIComponent(id);
  const base = page === 'main' ? `#/diagnosis/${slug}` : `#/diagnosis/${slug}/${page}`;
  return cite ? `${base}?cite=${encodeURIComponent(cite)}` : base;
}

export default function App() {
  const [theme, setTheme] = useState<'light' | 'dark'>(() => {
    const saved = localStorage.getItem('nosology-theme');
    return saved === 'dark' ? 'dark' : 'light';
  });
  const [atlas, setAtlas] = useState<AtlasPayload | null>(null);
  const [health, setHealth] = useState<HealthPayload | null>(null);
  const [loadError, setLoadError] = useState('');

  const [route, setRoute] = useState<ParsedRoute>(parseHashRoute);
  const [selectedId, setSelectedId] = useState<string | null>(
    () => parseHashRoute().diagnosisId || 'major_depressive_disorder'
  );
  const [researchTarget, setResearchTarget] = useState<{
    node: DiagnosisNode;
    hasExisting: boolean;
  } | null>(null);
  const [showAddModal, setShowAddModal] = useState(false);
  const [showBackendModal, setShowBackendModal] = useState(false);
  const [backendUrlInput, setBackendUrlInput] = useState(getLiveBackendUrl);
  const [activeRun, setActiveRun] = useState<ResearchRun | null>(null);

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('nosology-theme', theme);
  }, [theme]);

  const loadData = useCallback(async () => {
    try {
      const [atlasData, healthData] = await Promise.all([fetchAtlas(), fetchHealth()]);
      setAtlas(atlasData);
      setHealth(healthData);
      setLoadError('');
    } catch (err) {
      setLoadError(err instanceof Error ? err.message : 'Unable to connect to Nosology Atlas backend.');
    }
  }, []);

  useEffect(() => {
    let active = true;
    Promise.all([fetchAtlas(), fetchHealth()])
      .then(([atlasData, healthData]) => {
        if (!active) return;
        setAtlas(atlasData);
        setHealth(healthData);
        setLoadError('');
      })
      .catch((err) => {
        if (!active) return;
        setLoadError(err instanceof Error ? err.message : 'Unable to connect to Nosology Atlas backend.');
      });
    return () => {
      active = false;
    };
  }, []);

  useEffect(() => {
    const onHash = () => {
      const parsed = parseHashRoute();
      setRoute(parsed);
      if (parsed.diagnosisId) setSelectedId(parsed.diagnosisId);
    };
    window.addEventListener('hashchange', onHash);
    return () => window.removeEventListener('hashchange', onHash);
  }, []);

  const openAtlas = useCallback((surface: 'graph' | 'directory' | 'interdisciplinary' = 'graph') => {
    window.location.hash =
      surface === 'interdisciplinary'
        ? '#/interdisciplinary'
        : surface === 'directory'
          ? '#/directory'
          : '#/atlas';
    setRoute({ view: 'atlas', atlasSurface: surface, diagnosisId: null, page: 'main', citePaperId: null });
  }, []);

  const openDossier = useCallback((id: string, page: DocType = 'main', cite?: string | null) => {
    setSelectedId(id);
    window.location.hash = buildDossierHash(id, page, cite);
    setRoute({ view: 'dossier', atlasSurface: 'graph', diagnosisId: id, page, citePaperId: cite || null });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }, []);

  const handleNavigatePage = useCallback(
    (page: DocType, cite?: string | null) => {
      if (!route.diagnosisId) return;
      openDossier(route.diagnosisId, page, cite);
    },
    [route.diagnosisId, openDossier]
  );

  const handleLaunchResearch = async (opts: {
    depth: ResearchDepth;
    max_cost_usd: number;
    start_from_stage?: 'discovery' | 'extraction' | 'analysis' | 'synthesis' | 'audit';
    include_tiers?: boolean;
  }) => {
    if (!researchTarget) return;
    const run = await startResearchRun(researchTarget.node.id, opts);
    setActiveRun(run);
    openDossier(researchTarget.node.id, 'main');
  };

  const handleGenerateTier = useCallback(async (diagnosisId: string, tier: ReaderLevel) => {
    const run = await startTierGeneration(diagnosisId, tier);
    setActiveRun(run);
  }, []);

  const handleSaveBackendUrl = () => {
    setLiveBackendUrl(backendUrlInput);
    setShowBackendModal(false);
    loadData();
  };

  const staticOnly = isStaticMode();
  const connectedLiveUrl = IS_STATIC_BUILD ? getLiveBackendUrl() : '';

  return (
    <div className="app-shell">
      <header className="topbar no-print">
        <button type="button" className="brand" onClick={() => openAtlas('graph')}>
          <span className="brand-title">Nosology Atlas</span>
          <span className="brand-sub">Psychiatric Comorbidity &amp; Meta-Research</span>
        </button>

        <nav className="topbar-nav" aria-label="Primary navigation">
          <button
            type="button"
            className={`nav-tab ${route.view === 'atlas' && route.atlasSurface !== 'interdisciplinary' ? 'active' : ''}`}
            onClick={() => openAtlas('graph')}
          >
            Atlas &amp; Prevalence
          </button>
          <button
            type="button"
            id="nav-interdisciplinary"
            className={`nav-tab ${route.view === 'atlas' && route.atlasSurface === 'interdisciplinary' ? 'active' : ''}`}
            onClick={() => openAtlas('interdisciplinary')}
          >
            Interdisciplinary
          </button>
          {selectedId && (
            <button
              type="button"
              className={`nav-tab ${route.view === 'dossier' ? 'active' : ''}`}
              onClick={() => openDossier(selectedId, 'main')}
            >
              Active Diagnosis
            </button>
          )}
        </nav>

        <div className="topbar-right">
          {atlas && (
            <div className="stat-chip">
              <strong>{atlas.meta.total_diagnoses}</strong> conditions ·{' '}
              <strong>{atlas.meta.researched_count}</strong> full hubs
              {(atlas.meta.preliminary_count ?? 0) > 0 && (
                <>
                  {' '}· <strong>{atlas.meta.preliminary_count}</strong> indexed
                </>
              )}
            </div>
          )}

          {IS_STATIC_BUILD && (
            <button
              type="button"
              id="btn-connect-backend"
              className="btn btn-sm"
              onClick={() => setShowBackendModal(true)}
              title="Connect to a local ./run.sh backend for live agent runs"
            >
              <Plug size={13} />
              {connectedLiveUrl ? 'Live Connected' : 'Connect Backend'}
            </button>
          )}

          {!staticOnly && (
            <button
              type="button"
              id="btn-add-condition"
              className="btn btn-sm"
              onClick={() => setShowAddModal(true)}
            >
              <Plus size={14} /> Add Condition
            </button>
          )}

          <button
            type="button"
            id="btn-theme-toggle"
            className="btn btn-icon"
            onClick={() => setTheme((t) => (t === 'light' ? 'dark' : 'light'))}
            aria-label={`Switch to ${theme === 'light' ? 'dark' : 'light'} theme`}
            title="Toggle light / dark theme"
          >
            {theme === 'light' ? <Moon size={16} /> : <Sun size={16} />}
          </button>
        </div>
      </header>

      <div className="disclaimer-strip no-print">
        <span>
          Interdisciplinary meta-research atlas for scholarly and educational exploration — not clinical diagnosis or medical advice.
        </span>
        <span>
          {staticOnly
            ? 'Public static edition · Connect local backend for live generation'
            : connectedLiveUrl
              ? `Connected to live backend (${connectedLiveUrl})`
              : health?.llm_configured
                ? `Live agents ready (${health.llm_provider})`
                : 'Local explorer mode · Add API key in .env for live agents'}
        </span>
      </div>

      {loadError && (
        <div style={{ padding: 24, maxWidth: 640, margin: '24px auto' }}>
          <div className="alert-banner error">
            <strong>Connection Error:</strong> {loadError}
          </div>
          <div style={{ display: 'flex', gap: 8 }}>
            <button type="button" className="btn" onClick={loadData}>
              Retry
            </button>
            {connectedLiveUrl && (
              <button
                type="button"
                className="btn"
                onClick={() => {
                  setLiveBackendUrl('');
                  setBackendUrlInput('');
                  loadData();
                }}
              >
                Reset to Static Edition
              </button>
            )}
          </div>
        </div>
      )}

      {atlas && route.view === 'atlas' && (
        <Suspense fallback={<div className="dossier-page"><p style={{ color: 'var(--muted)' }}>Loading interactive comorbidity atlas…</p></div>}>
          <AtlasView
            diagnoses={atlas.diagnoses}
            edges={atlas.edges}
            selectedId={selectedId}
            theme={theme}
            initialSurface={route.atlasSurface}
            onSurfaceChange={(s) => openAtlas(s)}
            onSelect={(id) => setSelectedId(id)}
            onOpenDossier={(id) => openDossier(id, 'main')}
            onRequestResearch={(node) =>
              setResearchTarget({ node, hasExisting: node.research_status === 'researched' })
            }
          />
        </Suspense>
      )}

      {atlas && route.view === 'dossier' && route.diagnosisId && (
        <DossierView
          diagnosisId={route.diagnosisId}
          page={route.page}
          citePaperId={route.citePaperId}
          allDiagnoses={atlas.diagnoses}
          health={health}
          activeRun={activeRun}
          onBack={() => openAtlas('graph')}
          onNavigatePage={handleNavigatePage}
          onOpenDiagnosis={(id) => openDossier(id, 'main')}
          onRequestResearch={(node, hasExisting) => setResearchTarget({ node, hasExisting })}
          onGenerateTier={handleGenerateTier}
          onRunStarted={(run) => setActiveRun(run)}
          onRunFinished={() => {
            loadData();
            setActiveRun(null);
          }}
          onOpenBackendModal={() => setShowBackendModal(true)}
        />
      )}

      {researchTarget && (
        <ResearchModal
          diagnosis={researchTarget.node}
          health={health}
          hasExistingRun={researchTarget.hasExisting}
          onClose={() => setResearchTarget(null)}
          onLaunch={handleLaunchResearch}
        />
      )}

      {showAddModal && (
        <AddDiagnosisModal
          health={health}
          onClose={() => setShowAddModal(false)}
          onAdded={(newNode) => {
            loadData();
            setSelectedId(newNode.id);
          }}
        />
      )}

      {showBackendModal && (
        <div
          className="modal-backdrop no-print"
          role="dialog"
          aria-modal="true"
          onClick={() => setShowBackendModal(false)}
        >
          <div className="modal-card" onClick={(e) => e.stopPropagation()}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
              <h2 className="modal-title" style={{ margin: 0 }}>
                Connect Live Local Backend
              </h2>
              <button
                type="button"
                className="btn btn-icon"
                onClick={() => setShowBackendModal(false)}
                aria-label="Close"
              >
                <X size={16} />
              </button>
            </div>
            <p style={{ fontSize: 13, color: 'var(--ink-secondary)', lineHeight: 1.55, margin: '0 0 14px' }}>
              Start <code>./run.sh</code> locally on your computer and enter its URL (default{' '}
              <code>http://127.0.0.1:8742</code>) to run live 6-agent research and generate Novice, Intermediate, or
              Expert reading-level pages directly from this web app. Leave blank to return to the read-only static edition.
            </p>
            <label style={{ display: 'flex', flexDirection: 'column', gap: 6, fontSize: 12.5 }}>
              <span style={{ fontWeight: 600 }}>Backend Base URL</span>
              <input
                type="url"
                className="input-field"
                placeholder="http://127.0.0.1:8742"
                value={backendUrlInput}
                onChange={(e) => setBackendUrlInput(e.target.value)}
              />
            </label>
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 8, marginTop: 18 }}>
              {connectedLiveUrl && (
                <button
                  type="button"
                  className="btn"
                  onClick={() => {
                    setBackendUrlInput('');
                    setLiveBackendUrl('');
                    setShowBackendModal(false);
                    loadData();
                  }}
                >
                  Disconnect
                </button>
              )}
              <button type="button" className="btn" onClick={() => setShowBackendModal(false)}>
                Cancel
              </button>
              <button type="button" className="btn btn-primary" onClick={handleSaveBackendUrl}>
                Save &amp; Connect
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
