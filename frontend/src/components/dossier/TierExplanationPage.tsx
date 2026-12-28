import { useEffect, useState } from 'react';
import { ArrowLeft, Loader2, Sparkles, Terminal } from 'lucide-react';
import { isStaticMode } from '../../api';
import type { DocType, HealthPayload, ReaderLevel, ResearchRun, TierPagePayload } from '../../types';
import { RichMarkdown } from '../../utils/format';

interface TierExplanationPageProps {
  payload: TierPagePayload;
  health: HealthPayload | null;
  activeRun: ResearchRun | null;
  onCiteClick: (paperId: string) => void;
  onNavigatePage: (page: DocType) => void;
  onGenerateTier: (tier: ReaderLevel) => Promise<void>;
  onOpenBackendModal: () => void;
}

const TIER_LABELS: Record<ReaderLevel, { title: string; subtitle: string; badge: string }> = {
  novice: {
    title: 'Novice Explanation',
    subtitle: 'Warm, jargon-free plain English preserving scientific nuance and uncertainties',
    badge: 'Plain English',
  },
  intermediate: {
    title: 'Intermediate Explanation',
    subtitle: 'Informed university & clinician-adjacent interdisciplinary depth',
    badge: 'Informed Reader',
  },
  expert: {
    title: 'Expert Monograph',
    subtitle: 'Specialist academic rigor across nosology, methodology, & philosophy of psychiatry',
    badge: 'Specialist Depth',
  },
};

export function TierExplanationPage({
  payload,
  health,
  activeRun,
  onCiteClick,
  onNavigatePage,
  onGenerateTier,
  onOpenBackendModal,
}: TierExplanationPageProps) {
  const { diagnosis, manifest, tier, report, audit } = payload;
  const meta = TIER_LABELS[tier];
  const [activeModId, setActiveModId] = useState<string>('validity_state_of_research');
  const [launching, setLaunching] = useState(false);
  const [errMsg, setErrMsg] = useState('');

  const staticOnly = isStaticMode();
  const liveReady = !staticOnly && Boolean(health?.llm_configured);
  const isRunning =
    launching ||
    Boolean(
      activeRun &&
        activeRun.diagnosis_id === diagnosis.id &&
        activeRun.job_type === 'tier' &&
        activeRun.target_tier === tier &&
        (activeRun.status === 'queued' || activeRun.status === 'running')
    );

  useEffect(() => {
    if (!report?.modules?.length) return;
    setActiveModId(report.modules[0].module_id);
    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries
          .filter((e) => e.isIntersecting)
          .sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
        if (visible.length > 0) {
          const mid = visible[0].target.id.replace(/^tier-mod-/, '');
          if (mid) setActiveModId(mid);
        }
      },
      { rootMargin: '-120px 0px -55% 0px', threshold: 0.05 }
    );
    for (const mod of report.modules) {
      const el = document.getElementById(`tier-mod-${mod.module_id}`);
      if (el) observer.observe(el);
    }
    return () => observer.disconnect();
  }, [report?.modules]);

  const handleGenerate = async () => {
    setErrMsg('');
    setLaunching(true);
    try {
      await onGenerateTier(tier);
    } catch (err) {
      setErrMsg(err instanceof Error ? err.message : 'Failed to start tier generation.');
    } finally {
      setLaunching(false);
    }
  };

  if (!report) {
    const canGenerate = manifest.paper_count > 0;
    return (
      <section className="unresearched-hero">
        <div className="meta-row" style={{ marginBottom: 8 }}>
          <span className="tag">{meta.badge}</span>
          <span className="tag">On-Demand Explanation Page</span>
        </div>
        <h2 style={{ fontFamily: 'var(--serif)', fontSize: 26, margin: '4px 0 8px' }}>
          {meta.title} Not Generated Yet
        </h2>
        <p style={{ color: 'var(--ink-secondary)', maxWidth: 680, lineHeight: 1.6, margin: '0 0 18px' }}>
          {meta.subtitle}. Reading-level explanation pages are generated on demand so you only create the depth you
          want—reusing the existing verified corpus ({manifest.paper_count} papers) with zero re-discovery.
        </p>

        {errMsg && <div className="alert-banner error">{errMsg}</div>}

        <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap', alignItems: 'center' }}>
          {liveReady ? (
            <button
              type="button"
              className="btn btn-primary"
              disabled={!canGenerate || isRunning}
              onClick={handleGenerate}
            >
              {isRunning ? <Loader2 size={15} className="spin-icon" /> : <Sparkles size={15} />}
              {isRunning ? `Generating ${meta.title}…` : `Generate ${meta.title}`}
            </button>
          ) : (
            <div className="alert-banner" style={{ width: '100%', margin: 0 }}>
              <strong style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
                <Terminal size={14} /> How to generate this page
              </strong>
              <p style={{ margin: '8px 0', fontSize: 13 }}>
                {staticOnly
                  ? 'You are browsing the read-only GitHub Pages edition. Connect a running local backend or generate via CLI:'
                  : 'Configure an LLM API key in .env, or generate via CLI:'}
              </p>
              <div style={{ fontSize: 12.5, display: 'flex', flexDirection: 'column', gap: 6 }}>
                <div>
                  • CLI: <code>python -m backend.cli generate-tier {diagnosis.id} --tier {tier}</code>
                </div>
                {staticOnly && (
                  <div>
                    • Or{' '}
                    <button
                      type="button"
                      className="cite-btn"
                      style={{ fontFamily: 'var(--sans)', fontSize: 12, padding: '2px 7px' }}
                      onClick={onOpenBackendModal}
                    >
                      Connect Local Backend URL
                    </button>{' '}
                    to unlock one-click tier generation here.
                  </div>
                )}
              </div>
            </div>
          )}

          <button type="button" className="btn" onClick={() => onNavigatePage('main')}>
            <ArrowLeft size={14} /> Back to Main Hub
          </button>
        </div>
      </section>
    );
  }

  return (
    <div>
      {/* Tier Page Banner */}
      <div
        className="exec-summary-box"
        style={{ marginBottom: 24, borderLeftWidth: 4 }}
      >
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 10, marginBottom: 10 }}>
          <div>
            <div className="kv-label" style={{ margin: 0 }}>
              {meta.title} · {meta.subtitle}
            </div>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            {audit && (
              <button
                type="button"
                className="audit-pill"
                onClick={() => onNavigatePage('audit')}
              >
                <span className={`audit-grade grade-${audit.grade}`}>{audit.grade}</span>
                <span>Tier Audit {audit.overall_score.toFixed(1)}/100</span>
              </button>
            )}
            <button type="button" className="btn btn-sm" onClick={() => onNavigatePage('main')}>
              <ArrowLeft size={13} /> Main Hub
            </button>
          </div>
        </div>
        <RichMarkdown text={report.executive_summary_md} onCiteClick={onCiteClick} />
      </div>

      {/* 2-Column Sticky TOC + 11 Deep Modules */}
      <div className="report-layout">
        <aside className="report-toc no-print" aria-label={`${meta.title} modules`}>
          <div className="report-toc-title">{meta.badge} · 11 Modules</div>
          {report.modules.map((mod, idx) => (
            <button
              key={mod.module_id}
              type="button"
              className={`toc-link ${activeModId === mod.module_id ? 'active' : ''}`}
              onClick={() => {
                setActiveModId(mod.module_id);
                document.getElementById(`tier-mod-${mod.module_id}`)?.scrollIntoView({ behavior: 'smooth' });
              }}
            >
              {idx + 1}. {mod.title}
            </button>
          ))}
        </aside>

        <div className="report-body">
          {report.modules.map((mod, idx) => (
            <article key={mod.module_id} id={`tier-mod-${mod.module_id}`} className="module-article">
              <div className="module-kicker">
                Module {String(idx + 1).padStart(2, '0')} · {tier}
              </div>
              <h2 className="module-h2">{mod.title}</h2>
              {mod.summary_takeaway && (
                <div className="module-takeaway">
                  <RichMarkdown text={mod.summary_takeaway} onCiteClick={onCiteClick} />
                </div>
              )}

              <RichMarkdown text={mod.body_md} onCiteClick={onCiteClick} />

              {mod.key_citations.length > 0 && (
                <div
                  style={{
                    marginTop: 18,
                    paddingTop: 12,
                    borderTop: '1px solid var(--border)',
                    display: 'flex',
                    flexWrap: 'wrap',
                    gap: 6,
                    alignItems: 'center',
                  }}
                >
                  <span style={{ fontSize: 11.5, color: 'var(--muted)', marginRight: 4 }}>Key sources:</span>
                  {mod.key_citations.map((cid) => (
                    <button
                      key={cid}
                      type="button"
                      className="cite-btn"
                      onClick={() => onCiteClick(cid)}
                    >
                      {cid}
                    </button>
                  ))}
                </div>
              )}
            </article>
          ))}
        </div>
      </div>
    </div>
  );
}
