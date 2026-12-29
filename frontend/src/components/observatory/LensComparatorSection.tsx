import { useMemo, useState } from 'react';
import { ArrowLeftRight, ArrowRight } from 'lucide-react';
import type { ConditionEpistemicRow, InterdisciplinaryAtlasPayload } from '../../types';
import {
  APPROACH_META,
  APPROACH_ORDER,
  getApproachForDiscipline,
  getDisciplineMeta,
  getTaxonomyMeta,
} from '../../utils/format';

interface LensComparatorSectionProps {
  data: InterdisciplinaryAtlasPayload;
  taxonomyLevel: 'approach' | 'discipline';
  onTaxonomyLevelChange: (level: 'approach' | 'discipline') => void;
  itemA: string;
  itemB: string;
  onChangePair: (a: string, b: string) => void;
  onOpenDossier: (id: string) => void;
}

function findConditionPerspective(
  condition: ConditionEpistemicRow,
  key: string,
  level: 'approach' | 'discipline',
  approachDisciplines?: Record<string, string[]>
): { discKey: string; framing: string; methods: string; blind_spots: string } | null {
  const persp = condition.perspectives || {};
  if (level === 'discipline') {
    if (persp[key]) return { discKey: key, ...persp[key] };
    // Graceful fallback to legacy lumped perspective keys in older hubs
    const legacyFallbacks: Record<string, string> = {
      neuroscience: 'neuroscience_genetics',
      genetics: 'neuroscience_genetics',
      sociology: 'sociology_anthropology',
      anthropology: 'sociology_anthropology',
      epidemiology: 'epidemiology_public_health',
      public_health: 'epidemiology_public_health',
      lived_experience: 'lived_experience_critical',
      critical_psychiatry: 'lived_experience_critical',
    };
    const fb = legacyFallbacks[key];
    if (fb && persp[fb]) return { discKey: fb, ...persp[fb] };
    return null;
  }

  // Approach level: match any member discipline perspective (or legacy key mapping to this approach)
  const members = approachDisciplines?.[key] || [];
  for (const m of members) {
    if (persp[m]) return { discKey: m, ...persp[m] };
  }
  for (const [pk, pv] of Object.entries(persp)) {
    if (getApproachForDiscipline(pk) === key) {
      return { discKey: pk, ...pv };
    }
  }
  return null;
}

export function LensComparatorSection({
  data,
  taxonomyLevel,
  onTaxonomyLevelChange,
  itemA,
  itemB,
  onChangePair,
  onOpenDossier,
}: LensComparatorSectionProps) {
  const hasApproachData = Boolean(data.approach_profiles && data.approach_global_matrix);
  const effectiveLevel: 'approach' | 'discipline' =
    taxonomyLevel === 'approach' && hasApproachData ? 'approach' : 'discipline';

  const options = useMemo(() => {
    if (effectiveLevel === 'approach') {
      return data.approaches || APPROACH_ORDER;
    }
    return data.disciplines;
  }, [data, effectiveLevel]);

  const activeA = options.includes(itemA) ? itemA : options[0] || '';
  const activeB = options.includes(itemB) ? itemB : options[1] || options[0] || '';

  const profiles =
    effectiveLevel === 'approach' && data.approach_profiles
      ? data.approach_profiles
      : data.discipline_profiles;
  const mat =
    effectiveLevel === 'approach' && data.approach_global_matrix
      ? data.approach_global_matrix
      : data.global_matrix;

  const profA = profiles.find((p) => p.discipline === activeA);
  const profB = profiles.find((p) => p.discipline === activeB);
  const idxA = mat.disciplines.indexOf(activeA);
  const idxB = mat.disciplines.indexOf(activeB);
  const shareAB = idxA >= 0 && idxB >= 0 ? (mat.matrix[idxA]?.[idxB] ?? 0) * 100 : 0;
  const shareBA = idxA >= 0 && idxB >= 0 ? (mat.matrix[idxB]?.[idxA] ?? 0) * 100 : 0;
  const cntAB = idxA >= 0 && idxB >= 0 ? mat.raw_counts[idxA]?.[idxB] ?? 0 : 0;
  const cntBA = idxA >= 0 && idxB >= 0 ? mat.raw_counts[idxB]?.[idxA] ?? 0 : 0;

  const auditedWithPerspectives = useMemo(
    () => data.conditions.filter((c) => Object.keys(c.perspectives || {}).length >= 2),
    [data.conditions]
  );

  const [compDiagId, setCompDiagId] = useState<string>('schizophrenia');

  const selectedCompCondition = useMemo(() => {
    if (!auditedWithPerspectives.length) return null;
    return (
      auditedWithPerspectives.find((c) => c.id === compDiagId) ||
      auditedWithPerspectives.find(
        (c) =>
          findConditionPerspective(c, activeA, effectiveLevel, data.approach_disciplines) &&
          findConditionPerspective(c, activeB, effectiveLevel, data.approach_disciplines)
      ) ||
      auditedWithPerspectives[0]
    );
  }, [auditedWithPerspectives, compDiagId, activeA, activeB, effectiveLevel, data.approach_disciplines]);

  const metaA = getTaxonomyMeta(activeA, effectiveLevel);
  const metaB = getTaxonomyMeta(activeB, effectiveLevel);

  return (
    <section className="chart-panel">
      <div
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'flex-start',
          gap: 16,
          flexWrap: 'wrap',
          marginBottom: 14,
        }}
      >
        <div>
          <div className="kv-label">Section 3 · The Outside View</div>
          <h2 className="chart-title" style={{ fontSize: 22 }}>
            {effectiveLevel === 'approach'
              ? 'Broad Approach-vs-Approach Lens Comparator'
              : 'Granular Discipline-vs-Discipline Lens Comparator'}
          </h2>
          <p className="chart-subtitle" style={{ marginBottom: 0 }}>
            {effectiveLevel === 'approach'
              ? 'Compare broad epistemic traditions head-to-head (e.g., Biological vs. Philosophical, or Psychological vs. Social) across citation flow, causal BPS ontology, and framing blind spots.'
              : 'Compare any two granular disciplines head-to-head (e.g., Neuroscience vs. Genetics, or Phenomenology vs. Psychiatry) across citation flow, BPS ontology, and framing excerpts.'}
          </p>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
          {hasApproachData && (
            <div className="segmented" role="tablist" aria-label="Comparator granularity">
              <button
                type="button"
                role="tab"
                aria-selected={effectiveLevel === 'approach'}
                className={effectiveLevel === 'approach' ? 'active' : ''}
                onClick={() => onTaxonomyLevelChange('approach')}
              >
                Approaches
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={effectiveLevel === 'discipline'}
                className={effectiveLevel === 'discipline' ? 'active' : ''}
                onClick={() => onTaxonomyLevelChange('discipline')}
              >
                Disciplines
              </button>
            </div>
          )}

          <select
            className="select-field"
            value={activeA}
            onChange={(e) => onChangePair(e.target.value, activeB)}
            aria-label="Lens A"
          >
            {options.map((k) => (
              <option key={k} value={k}>
                {getTaxonomyMeta(k, effectiveLevel).label}
              </option>
            ))}
          </select>
          <button
            type="button"
            className="btn btn-icon"
            onClick={() => onChangePair(activeB, activeA)}
            title="Swap lenses"
            aria-label="Swap lenses"
          >
            <ArrowLeftRight size={14} />
          </button>
          <select
            className="select-field"
            value={activeB}
            onChange={(e) => onChangePair(activeA, e.target.value)}
            aria-label="Lens B"
          >
            {options.map((k) => (
              <option key={k} value={k}>
                {getTaxonomyMeta(k, effectiveLevel).label}
              </option>
            ))}
          </select>
        </div>
      </div>

      {profA && profB && (
        <div className="obs-comparator-grid">
          {[
            {
              key: activeA,
              prof: profA,
              meta: metaA,
              otherShort: metaB.short,
              shareToOther: shareAB,
              cntToOther: cntAB,
              accentColor: 'var(--accent)',
            },
            {
              key: activeB,
              prof: profB,
              meta: metaB,
              otherShort: metaA.short,
              shareToOther: shareBA,
              cntToOther: cntBA,
              accentColor: 'var(--social)',
            },
          ].map((side) => (
            <div key={side.key} className="obs-disc-card">
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 8, marginBottom: 8 }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: 7 }}>
                  <span className="legend-dot" style={{ background: side.meta.color }} />
                  <h3 style={{ margin: 0, fontFamily: 'var(--serif)', fontSize: 18 }}>{side.prof.label}</h3>
                </div>
                {effectiveLevel === 'discipline' && (
                  <span
                    className="tag"
                    style={{ fontSize: 10.5, color: APPROACH_META[getApproachForDiscipline(side.key)].color }}
                  >
                    {APPROACH_META[getApproachForDiscipline(side.key)].short}
                  </span>
                )}
              </div>

              {effectiveLevel === 'approach' && side.prof.disciplines && side.prof.disciplines.length > 0 && (
                <div className="meta-row" style={{ marginBottom: 8 }}>
                  {side.prof.disciplines.map((d) => (
                    <span key={d} className="tag" style={{ fontSize: 10.5 }}>
                      {getDisciplineMeta(d).short}
                    </span>
                  ))}
                </div>
              )}

              <div className="obs-disc-stats">
                <span>
                  <strong>{side.prof.total_papers.toLocaleString()}</strong> works ({side.prof.share_of_atlas_pct}%)
                </span>
                <span>
                  Self-cite: <strong>{side.prof.self_citation_pct.toFixed(1)}%</strong>
                </span>
                <span>
                  Absent/Sparse in <strong>{side.prof.conditions_sparse}</strong>/{data.summary.total_conditions} conditions
                </span>
              </div>

              <div style={{ margin: '10px 0' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 11.5, marginBottom: 4 }}>
                  <span>Avg Causal Ontology (BPS)</span>
                  <span style={{ fontFamily: 'var(--mono)' }}>
                    {side.prof.avg_bps
                      ? `B ${side.prof.avg_bps.bio.toFixed(0)}% · P ${side.prof.avg_bps.psycho.toFixed(0)}% · S ${side.prof.avg_bps.social.toFixed(0)}%`
                      : 'No extracted data'}
                  </span>
                </div>
                {side.prof.avg_bps ? (
                  <div className="meter-track" style={{ height: 9 }}>
                    <div style={{ width: `${side.prof.avg_bps.bio}%`, background: 'var(--bio)' }} />
                    <div style={{ width: `${side.prof.avg_bps.psycho}%`, background: 'var(--psycho)' }} />
                    <div style={{ width: `${side.prof.avg_bps.social}%`, background: 'var(--social)' }} />
                  </div>
                ) : (
                  <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>
                    No deeply extracted papers in this {effectiveLevel} yet.
                  </div>
                )}
              </div>

              <div style={{ fontSize: 12, color: 'var(--ink-secondary)' }}>
                Cites <strong>{side.otherShort}</strong>:{' '}
                <strong style={{ fontFamily: 'var(--mono)', color: side.accentColor }}>
                  {side.shareToOther.toFixed(1)}%
                </strong>{' '}
                ({side.cntToOther.toLocaleString()} resolved refs)
              </div>
            </div>
          ))}
        </div>
      )}

      {selectedCompCondition && (
        <div style={{ marginTop: 16, paddingTop: 14, borderTop: '1px solid var(--border)' }}>
          <div
            style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              flexWrap: 'wrap',
              gap: 10,
              marginBottom: 12,
            }}
          >
            <div style={{ fontSize: 13, fontWeight: 600 }}>
              Concrete Interface Example — How Both Lenses Frame the Same Condition:
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
              <select
                className="select-field"
                value={selectedCompCondition.id}
                onChange={(e) => setCompDiagId(e.target.value)}
                aria-label="Choose audited condition to compare"
              >
                {auditedWithPerspectives.map((c) => (
                  <option key={c.id} value={c.id}>
                    {c.name}
                  </option>
                ))}
              </select>
              <button
                type="button"
                className="btn btn-sm"
                onClick={() => onOpenDossier(selectedCompCondition.id)}
              >
                Open Hub <ArrowRight size={12} />
              </button>
            </div>
          </div>

          <div className="obs-comparator-grid">
            {[activeA, activeB].map((key, idx) => {
              const p = findConditionPerspective(
                selectedCompCondition,
                key,
                effectiveLevel,
                data.approach_disciplines
              );
              const meta = getTaxonomyMeta(key, effectiveLevel);
              return (
                <div key={`${key}-${idx}`} className="perspective-card" style={{ margin: 0 }}>
                  <h4>
                    <span className="legend-dot" style={{ background: meta.color, marginRight: 6 }} />
                    {meta.label} on {selectedCompCondition.short_name}
                    {p && p.discKey !== key && (
                      <span style={{ fontSize: 11, fontWeight: 400, color: 'var(--muted)', marginLeft: 6 }}>
                        ({getDisciplineMeta(p.discKey).short})
                      </span>
                    )}
                  </h4>
                  {p ? (
                    <>
                      <p>
                        <strong>Primary Framing:</strong> {p.framing}
                      </p>
                      <p>
                        <strong>Methods:</strong> {p.methods}
                      </p>
                      <p style={{ color: 'var(--social)' }}>
                        <strong>Structural Blind Spots:</strong> {p.blind_spots}
                      </p>
                    </>
                  ) : (
                    <p style={{ color: 'var(--muted)' }}>
                      No dedicated perspective card extracted for {meta.short} in this condition’s hub yet.
                    </p>
                  )}
                </div>
              );
            })}
          </div>
        </div>
      )}
    </section>
  );
}
