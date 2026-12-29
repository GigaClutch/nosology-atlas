import { useEffect, useState } from 'react';
import { Eye, Layers } from 'lucide-react';
import { fetchInterdisciplinaryAtlas } from '../api';
import type { InterdisciplinaryAtlasPayload } from '../types';
import { getTaxonomyMeta } from '../utils/format';
import { MetricInfo } from './MetricInfo';
import { BlindSpotLeaderboardSection } from './observatory/BlindSpotLeaderboardSection';
import { CitationMatrixSection } from './observatory/CitationMatrixSection';
import { EpistemicScatterSection } from './observatory/EpistemicScatterSection';
import { LensComparatorSection } from './observatory/LensComparatorSection';

interface InterdisciplinaryViewProps {
  onOpenDossier: (id: string) => void;
  onSelectCondition?: (id: string) => void;
}

export function InterdisciplinaryView({ onOpenDossier }: InterdisciplinaryViewProps) {
  const [data, setData] = useState<InterdisciplinaryAtlasPayload | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  // Shared taxonomy resolution across Section 1 (Matrix) and Section 3 (Comparator)
  const [taxonomyLevel, setTaxonomyLevel] = useState<'approach' | 'discipline'>('approach');
  const [approachPair, setApproachPair] = useState<[string, string]>(['philosophical', 'biological']);
  const [disciplinePair, setDisciplinePair] = useState<[string, string]>([
    'philosophy_of_psychiatry',
    'psychiatry',
  ]);

  useEffect(() => {
    let active = true;
    fetchInterdisciplinaryAtlas()
      .then((payload) => {
        if (!active) return;
        setData(payload);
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

  if (loading) {
    return (
      <div className="obs-page">
        <p style={{ color: 'var(--muted)' }}>Aggregating cross-disciplinary citation boundaries across all 100 conditions…</p>
      </div>
    );
  }

  if (error || !data) {
    return (
      <div className="obs-page">
        <div className="alert-banner error">{error || 'Unable to load Interdisciplinary Observatory.'}</div>
      </div>
    );
  }

  const s = data.summary;
  const hasApproachData = Boolean(data.approach_global_matrix);
  const effectiveLevel: 'approach' | 'discipline' =
    taxonomyLevel === 'approach' && hasApproachData ? 'approach' : 'discipline';
  const activeWall =
    effectiveLevel === 'approach'
      ? s.widest_approach_wall ?? s.widest_asymmetric_wall
      : s.widest_asymmetric_wall;
  const activeCohesion =
    effectiveLevel === 'approach' && s.approach_cohesion != null
      ? s.approach_cohesion
      : s.global_cohesion;
  const activeSilo =
    effectiveLevel === 'approach' && s.approach_silo_index != null
      ? s.approach_silo_index
      : s.global_silo_index;

  const [compA, compB] = effectiveLevel === 'approach' ? approachPair : disciplinePair;

  const handleSelectPairFromMatrix = (level: 'approach' | 'discipline', a: string, b: string) => {
    setTaxonomyLevel(level);
    if (level === 'approach') {
      setApproachPair([a, b]);
    } else {
      setDisciplinePair([a, b]);
    }
  };

  return (
    <div className="obs-page">
      {/* Editorial Outside-View Header */}
      <header className="obs-hero">
        <div className="meta-row" style={{ marginBottom: 8 }}>
          <span className="tag tag-core">
            <Eye size={12} /> Philosophy-of-Science Outside View
          </span>
          <span className="tag">
            <Layers size={12} /> 4 Broad Approaches · {data.disciplines.length} Granular Disciplines ·{' '}
            {s.total_conditions} Conditions · {s.audited_hubs} Audited Hubs
          </span>
        </div>
        <h1 className="obs-title">Interdisciplinary Meta-Research Observatory</h1>
        <p className="obs-lead">
          Psychiatric nosology sits at the fault line of <strong>Biological</strong>, <strong>Psychological</strong>,{' '}
          <strong>Social</strong>, and <strong>Philosophical</strong> paradigms — spanning {data.disciplines.length}{' '}
          distinct research disciplines from Neuroscience, Genetics, and Psychopharmacology to Sociology, Anthropology,
          History, Phenomenology, Bioethics, and Lived Experience. This observatory aggregates empirical reference
          graphs and causal framings across all <strong>{s.total_conditions}</strong> diagnoses to expose citation walls
          that remain invisible from inside any single paradigm.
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
              Symmetric OpenAlex &amp; Europe PMC reference edges
            </div>
          </div>

          <div className="metric-panel">
            <div className="metric-panel-label">
              <span>
                {effectiveLevel === 'approach' ? '4-Approach Cohesion' : '17-Discipline Cohesion'}
              </span>
              <MetricInfo
                metricId="interdisciplinary_cohesion"
                liveContextTitle="Atlas-Wide Citation Flow"
                liveRows={[
                  { label: '4-Approach Cohesion', value: `${(s.approach_cohesion ?? s.global_cohesion).toFixed(1)} / 100` },
                  { label: '17-Discipline Cohesion', value: `${s.global_cohesion.toFixed(1)} / 100` },
                  { label: 'Active Silo Rate', value: `${activeSilo.toFixed(1)}%` },
                  { label: 'Resolved Reference Edges', value: s.total_resolved_citation_edges.toLocaleString() },
                ]}
              />
            </div>
            <div className="metric-panel-value">
              {activeCohesion.toFixed(1)}
              <span style={{ fontSize: 13, color: 'var(--muted)', fontFamily: 'var(--sans)' }}> / 100</span>
            </div>
            <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>
              {activeSilo.toFixed(1)}% within-{effectiveLevel === 'approach' ? 'approach' : 'discipline'} self-citation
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
            ) : activeWall ? (
              <>
                <div style={{ fontFamily: 'var(--serif)', fontSize: 17, fontWeight: 600, lineHeight: 1.2, marginBottom: 4 }}>
                  {getTaxonomyMeta(activeWall.citing_discipline, effectiveLevel).short} →{' '}
                  {getTaxonomyMeta(activeWall.cited_discipline, effectiveLevel).short}
                </div>
                <div style={{ fontSize: 11.5, color: 'var(--social)', fontFamily: 'var(--mono)', fontWeight: 600 }}>
                  {activeWall.citing_to_cited_pct}% vs {activeWall.cited_to_citing_pct}% (+{activeWall.asymmetry_gap_pp}pp)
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

      <CitationMatrixSection
        data={data}
        taxonomyLevel={effectiveLevel}
        onTaxonomyLevelChange={setTaxonomyLevel}
        onSelectPair={handleSelectPairFromMatrix}
        onOpenDossier={onOpenDossier}
      />

      <EpistemicScatterSection conditions={data.conditions} onOpenDossier={onOpenDossier} />

      <LensComparatorSection
        data={data}
        taxonomyLevel={effectiveLevel}
        onTaxonomyLevelChange={setTaxonomyLevel}
        itemA={compA}
        itemB={compB}
        onChangePair={(a, b) => {
          if (effectiveLevel === 'approach') setApproachPair([a, b]);
          else setDisciplinePair([a, b]);
        }}
        onOpenDossier={onOpenDossier}
      />

      <BlindSpotLeaderboardSection conditions={data.conditions} onOpenDossier={onOpenDossier} />
    </div>
  );
}
