import { useState } from 'react';
import {
  ArrowRight,
  FileText,
  GraduationCap,
  Loader2,
  Microscope,
  RefreshCw,
  Sparkles,
  Terminal,
} from 'lucide-react';
import { isStaticMode } from '../../api';
import type { DocStatus, DossierManifest, HealthPayload, ReaderLevel, ResearchRun } from '../../types';
import { docPageHref } from '../../utils/format';

interface TierCardsStripProps {
  diagnosisId: string;
  diagnosisName: string;
  manifest: DossierManifest;
  health: HealthPayload | null;
  activeRun: ResearchRun | null;
  canGenerate: boolean;
  onOpenTier: (tier: ReaderLevel) => void;
  onGenerateTier: (tier: ReaderLevel) => Promise<void>;
  onOpenBackendModal: () => void;
}

const TIER_INFO: {
  tier: ReaderLevel;
  title: string;
  subtitle: string;
  description: string;
  icon: typeof FileText;
}[] = [
  {
    tier: 'novice',
    title: 'Novice Explanation',
    subtitle: 'Plain English · Jargon-Free',
    description:
      'Accessible 11-module guide explaining what researchers agree on, what remains contested, and how lived experience fits in.',
    icon: FileText,
  },
  {
    tier: 'intermediate',
    title: 'Intermediate Explanation',
    subtitle: 'University & Clinician-Adjacent',
    description:
      'Nuanced 11-module synthesis covering GWAS, RCTs, DSM-5-TR vs. ICD-11 debates, biopsychosocial framing, and key studies.',
    icon: GraduationCap,
  },
  {
    tier: 'expert',
    title: 'Expert Monograph',
    subtitle: 'Specialist & Philosophy of Science',
    description:
      'Research-grade 11-module deep dive on taxometrics, pleiotropy, WEIRD sampling bias, citation silos, and psychiatric nosology.',
    icon: Microscope,
  },
];

export function TierCardsStrip({
  diagnosisId,
  diagnosisName,
  manifest,
  health,
  activeRun,
  canGenerate,
  onOpenTier,
  onGenerateTier,
  onOpenBackendModal,
}: TierCardsStripProps) {
  const [busyTier, setBusyTier] = useState<ReaderLevel | null>(null);
  const [tierError, setTierError] = useState('');
  const [showCliDrawerFor, setShowCliDrawerFor] = useState<ReaderLevel | null>(null);

  const staticOnly = isStaticMode();
  const liveReady = !staticOnly && Boolean(health?.llm_configured);

  const handleTrigger = async (tier: ReaderLevel) => {
    setTierError('');
    if (!liveReady) {
      setShowCliDrawerFor((prev) => (prev === tier ? null : tier));
      return;
    }
    setBusyTier(tier);
    try {
      await onGenerateTier(tier);
    } catch (err) {
      setTierError(err instanceof Error ? err.message : `Failed to start ${tier} generation.`);
    } finally {
      setBusyTier(null);
    }
  };

  return (
    <section className="tier-strip-section" aria-labelledby="tier-strip-heading">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', flexWrap: 'wrap', gap: 10, marginBottom: 12 }}>
        <div>
          <div className="kv-label">On-Demand Reader-Level Pages</div>
          <h2 id="tier-strip-heading" style={{ fontFamily: 'var(--serif)', fontSize: 22, margin: '2px 0 0' }}>
            Reading-Level Explanations
          </h2>
        </div>
        <span style={{ fontSize: 12.5, color: 'var(--muted)' }}>
          Separate standalone documents generated on demand from the verified corpus — never forced by default.
        </span>
      </div>

      {tierError && <div className="alert-banner error">{tierError}</div>}

      <div className="tier-cards-grid">
        {TIER_INFO.map((item) => {
          const entry = manifest.documents?.[item.tier];
          const isRunningNow =
            Boolean(
              activeRun &&
                activeRun.diagnosis_id === diagnosisId &&
                activeRun.job_type === 'tier' &&
                activeRun.target_tier === item.tier &&
                (activeRun.status === 'queued' || activeRun.status === 'running')
            ) || busyTier === item.tier;
          const status: DocStatus = isRunningNow
            ? 'generating'
            : ((entry?.status as DocStatus) || 'not_generated');
          const Icon = item.icon;

          return (
            <article key={item.tier} className={`tier-card tier-card-${status}`}>
              <div className="tier-card-top">
                <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                  <Icon size={17} style={{ color: 'var(--accent)' }} />
                  <div>
                    <h3 className="tier-card-title">{item.title}</h3>
                    <div className="tier-card-sub">{item.subtitle}</div>
                  </div>
                </div>
                {status === 'ready' && entry?.audit_grade && (
                  <span className={`audit-grade grade-${entry.audit_grade}`} title={`Scoped audit grade ${entry.audit_grade}`}>
                    {entry.audit_grade}
                  </span>
                )}
                {status === 'not_generated' && <span className="tag">On demand</span>}
                {status === 'stale' && <span className="tag tag-contested">Update available</span>}
                {status === 'generating' && (
                  <span className="tag tag-core">
                    <Loader2 size={11} className="spin-icon" /> Generating
                  </span>
                )}
              </div>

              <p className="tier-card-desc">{item.description}</p>

              <div className="tier-card-footer">
                {status === 'ready' || status === 'stale' ? (
                  <>
                    <div style={{ fontSize: 11.5, color: 'var(--muted)', fontFamily: 'var(--mono)' }}>
                      {entry?.word_count ? `${entry.word_count.toLocaleString()} words` : '11 modules'}
                      {entry?.audit_score ? ` · ${entry.audit_score.toFixed(0)}/100` : ''}
                    </div>
                    <div style={{ display: 'flex', gap: 6 }}>
                      {liveReady && (
                        <button
                          type="button"
                          className="btn btn-sm"
                          title={`Regenerate ${item.title}`}
                          onClick={() => handleTrigger(item.tier)}
                        >
                          <RefreshCw size={12} />
                        </button>
                      )}
                      <a
                        href={docPageHref(diagnosisId, item.tier)}
                        className="btn btn-sm btn-primary"
                        onClick={(e) => {
                          if (!e.metaKey && !e.ctrlKey && !e.shiftKey) {
                            e.preventDefault();
                            onOpenTier(item.tier);
                          }
                        }}
                      >
                        Open Page <ArrowRight size={12} />
                      </a>
                    </div>
                  </>
                ) : status === 'generating' ? (
                  <div style={{ fontSize: 12, color: 'var(--accent)', fontWeight: 500 }}>
                    Synthesizing &amp; auditing 11 modules…
                  </div>
                ) : (
                  <>
                    <span style={{ fontSize: 11.5, color: 'var(--muted)' }}>
                      {canGenerate ? 'Not generated yet' : 'Requires base corpus'}
                    </span>
                    <button
                      type="button"
                      id={`btn-generate-tier-${item.tier}`}
                      className="btn btn-sm"
                      disabled={!canGenerate}
                      onClick={() => handleTrigger(item.tier)}
                    >
                      <Sparkles size={12} />
                      Generate {item.tier[0].toUpperCase() + item.tier.slice(1)}
                    </button>
                  </>
                )}
              </div>
            </article>
          );
        })}
      </div>

      {showCliDrawerFor && !liveReady && (
        <div className="alert-banner" style={{ marginTop: 14 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 10, flexWrap: 'wrap' }}>
            <strong style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
              <Terminal size={15} />
              Generate {showCliDrawerFor.toUpperCase()} page for {diagnosisName}
            </strong>
            <button
              type="button"
              className="btn btn-sm"
              onClick={() => setShowCliDrawerFor(null)}
            >
              Dismiss
            </button>
          </div>
          <p style={{ margin: '8px 0', fontSize: 13, color: 'var(--ink-secondary)' }}>
            {staticOnly
              ? 'You are viewing the public read-only GitHub Pages edition. To generate new reading-level pages on demand:'
              : 'No external LLM API key is configured on this local server yet.'}
          </p>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 8, fontSize: 12.5 }}>
            <div>
              <strong>Option 1 — Connect a running local backend:</strong> Start <code>./run.sh</code> locally and{' '}
              <button
                type="button"
                className="cite-btn"
                style={{ fontFamily: 'var(--sans)', fontSize: 12, padding: '2px 7px' }}
                onClick={onOpenBackendModal}
              >
                Connect Live Backend URL
              </button>{' '}
              to unlock one-click tier buttons right here.
            </div>
            <div>
              <strong>Option 2 — CLI (reuses verified corpus, ~$0.07):</strong>{' '}
              <code>python -m backend.cli generate-tier {diagnosisId} --tier {showCliDrawerFor}</code>
            </div>
            <div>
              <strong>Option 3 — Zero API credit workflow:</strong> Ask your coding agent to write{' '}
              <code>data/dossiers/{diagnosisId}/{showCliDrawerFor}.md</code> from the stored evidence packet and commit via{' '}
              <code>python -m backend.cli sync-disk</code>.
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
