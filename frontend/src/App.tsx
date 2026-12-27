import { useCallback, useEffect, useState } from 'react';
import { Moon, Plus, Sun } from 'lucide-react';
import { fetchAtlas, fetchHealth, IS_STATIC_MODE, startResearchRun } from './api';
import { AddDiagnosisModal } from './components/AddDiagnosisModal';
import { ResearchModal } from './components/ResearchModal';
import type { AtlasPayload, DiagnosisNode, HealthPayload, ResearchDepth, ResearchRun } from './types';
import { AtlasView } from './views/AtlasView';
import { DossierView } from './views/DossierView';

function parseHashRoute(): { view: 'atlas' | 'dossier'; diagnosisId: string | null } {
  const hash = window.location.hash.replace(/^#\/?/, '');
  if (hash.startsWith('diagnosis/')) {
    const id = decodeURIComponent(hash.slice('diagnosis/'.length));
    if (id) return { view: 'dossier', diagnosisId: id };
  }
  return { view: 'atlas', diagnosisId: null };
}

export default function App() {
  const [theme, setTheme] = useState<'light' | 'dark'>(() => {
    const saved = localStorage.getItem('nosology-theme');
    return saved === 'dark' ? 'dark' : 'light';
  });
  const [atlas, setAtlas] = useState<AtlasPayload | null>(null);
  const [health, setHealth] = useState<HealthPayload | null>(null);
  const [loadError, setLoadError] = useState('');

  const [route, setRoute] = useState(parseHashRoute);
  const [selectedId, setSelectedId] = useState<string | null>('major_depressive_disorder');
  const [researchTarget, setResearchTarget] = useState<{
    node: DiagnosisNode;
    hasExisting: boolean;
  } | null>(null);
  const [showAddModal, setShowAddModal] = useState(false);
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
    loadData();
  }, [loadData]);

  useEffect(() => {
    const onHash = () => setRoute(parseHashRoute());
    window.addEventListener('hashchange', onHash);
    return () => window.removeEventListener('hashchange', onHash);
  }, []);

  const openAtlas = () => {
    window.location.hash = '#/atlas';
    setRoute({ view: 'atlas', diagnosisId: null });
  };

  const openDossier = (id: string) => {
    setSelectedId(id);
    window.location.hash = `#/diagnosis/${encodeURIComponent(id)}`;
    setRoute({ view: 'dossier', diagnosisId: id });
  };

  const handleLaunchResearch = async (opts: {
    depth: ResearchDepth;
    max_cost_usd: number;
    start_from_stage?: 'discovery' | 'extraction' | 'analysis' | 'synthesis' | 'audit';
  }) => {
    if (!researchTarget) return;
    const run = await startResearchRun(researchTarget.node.id, opts);
    setActiveRun(run);
    openDossier(researchTarget.node.id);
  };

  return (
    <div className="app-shell">
      <header className="topbar">
        <button type="button" className="brand" onClick={openAtlas}>
          <span className="brand-title">Nosology Atlas</span>
          <span className="brand-sub">Psychiatric Comorbidity &amp; Meta-Research</span>
        </button>

        <nav className="topbar-nav" aria-label="Primary navigation">
          <button
            type="button"
            className={`nav-tab ${route.view === 'atlas' ? 'active' : ''}`}
            onClick={openAtlas}
          >
            Atlas &amp; Prevalence
          </button>
          {selectedId && (
            <button
              type="button"
              className={`nav-tab ${route.view === 'dossier' ? 'active' : ''}`}
              onClick={() => openDossier(selectedId)}
            >
              Active Dossier
            </button>
          )}
        </nav>

        <div className="topbar-right">
          {atlas && (
            <div className="stat-chip">
              <strong>{atlas.meta.total_diagnoses}</strong> conditions ·{' '}
              <strong>{atlas.meta.total_edges}</strong> links ·{' '}
              <strong>{atlas.meta.researched_count}</strong> researched
            </div>
          )}

          {!IS_STATIC_MODE && (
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

      <div className="disclaimer-strip">
        <span>
          Interdisciplinary meta-research atlas for scholarly and educational exploration — not clinical diagnosis or medical advice.
        </span>
        <span>
          {IS_STATIC_MODE
            ? 'Read-only static edition'
            : health?.llm_configured
              ? `Live agents ready (${health.llm_provider})`
              : 'Local explorer mode · Add API key in .env to run live research agents'}
        </span>
      </div>

      {loadError && (
        <div style={{ padding: 24, maxWidth: 640, margin: '24px auto' }}>
          <div className="alert-banner error">
            <strong>Connection Error:</strong> {loadError}
          </div>
          <button type="button" className="btn" onClick={loadData}>
            Retry
          </button>
        </div>
      )}

      {atlas && route.view === 'atlas' && (
        <AtlasView
          diagnoses={atlas.diagnoses}
          edges={atlas.edges}
          selectedId={selectedId}
          theme={theme}
          onSelect={(id) => setSelectedId(id)}
          onOpenDossier={openDossier}
          onRequestResearch={(node) =>
            setResearchTarget({ node, hasExisting: node.research_status === 'researched' })
          }
        />
      )}

      {atlas && route.view === 'dossier' && route.diagnosisId && (
        <DossierView
          diagnosisId={route.diagnosisId}
          allDiagnoses={atlas.diagnoses}
          activeRun={activeRun}
          onBack={openAtlas}
          onOpenDiagnosis={openDossier}
          onRequestResearch={(node, hasExisting) => setResearchTarget({ node, hasExisting })}
          onRunFinished={() => {
            loadData();
            setActiveRun(null);
          }}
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
    </div>
  );
}
