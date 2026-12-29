import { useEffect, useRef, useState } from 'react';
import { subscribeRunStream } from '../api';
import type { ResearchRun } from '../types';

interface LiveRunMonitorProps {
  run: ResearchRun;
  onFinished: () => void;
  onDismiss?: () => void;
}

const CORE_STAGE_META = [
  { key: 'discovery', label: 'Agent 2: Discovery' },
  { key: 'extraction', label: 'Agent 3: Extraction' },
  { key: 'analysis', label: 'Agent 5: Data Analysis' },
  { key: 'synthesis', label: 'Agent 4: Executive Hub' },
  { key: 'audit', label: 'Agent 6: Base Audit' },
];

const TIER_STAGE_META = [
  { key: 'synthesis', label: 'Agent 4: Reading-Level Synthesis' },
  { key: 'audit', label: 'Agent 6: Scoped Tier Audit' },
];

export function LiveRunMonitor({ run, onFinished, onDismiss }: LiveRunMonitorProps) {
  const isTierJob = run.job_type === 'tier';
  const stageMeta = isTierJob ? TIER_STAGE_META : CORE_STAGE_META;

  const [progress, setProgress] = useState(run.progress_pct);
  const [stageStatus, setStageStatus] = useState<Record<string, string>>(run.stage_status);
  const [costUsd, setCostUsd] = useState(run.total_cost_usd);
  const [status, setStatus] = useState(run.status);
  const [errorMsg, setErrorMsg] = useState(run.error_message);
  const [logs, setLogs] = useState<string[]>([
    isTierJob
      ? `[${run.run_id}] Queued on-demand ${run.target_tier || ''} explanation page (reusing verified corpus; cap $${run.max_cost_usd.toFixed(2)})`
      : `[${run.run_id}] Queued ${run.depth} research run (cap $${run.max_cost_usd.toFixed(2)})`,
  ]);

  // Keep onFinished in a ref so parent re-renders NEVER reconnect SSE EventSource
  const onFinishedRef = useRef(onFinished);
  useEffect(() => {
    onFinishedRef.current = onFinished;
  }, [onFinished]);

  useEffect(() => {
    const unsub = subscribeRunStream(run.run_id, (ev) => {
      if (typeof ev.progress_pct === 'number') setProgress(ev.progress_pct);
      if (ev.stage_status && typeof ev.stage_status === 'object') {
        setStageStatus(ev.stage_status as Record<string, string>);
      }
      if (typeof ev.total_cost_usd === 'number') setCostUsd(ev.total_cost_usd);
      if (typeof ev.message === 'string' && ev.message) {
        setLogs((prev) => [...prev.slice(-60), `[${String(ev.stage || ev.type)}] ${ev.message}`]);
      }
      if (ev.type === 'completed') {
        setStatus('completed');
        setProgress(100);
        onFinishedRef.current();
      } else if (ev.type === 'failed') {
        setStatus('failed');
        setErrorMsg(String(ev.error || 'Research run failed.'));
      }
    });
    return unsub;
  }, [run.run_id]);

  return (
    <section className="monitor-panel" aria-live="polite">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: 12 }}>
        <div>
          <div className="kv-label">
            {isTierJob
              ? `On-Demand ${(run.target_tier || '').toUpperCase()} Tier Job · ${run.run_id}`
              : `Live Research Pipeline Run · ${run.run_id}`}
          </div>
          <strong style={{ fontSize: 15 }}>
            {status === 'completed'
              ? isTierJob
                ? `${(run.target_tier || 'Tier').toUpperCase()} explanation page completed and audited`
                : 'Executive Hub dossier completed and audited'
              : status === 'failed'
                ? 'Pipeline encountered an error'
                : isTierJob
                  ? `Generating ${run.target_tier} explanation page (${progress}%)`
                  : `Running ${run.depth} dossier pipeline (${progress}%)`}
          </strong>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
          <div style={{ fontFamily: 'var(--mono)', fontSize: 12.5 }}>
            Spend: <strong>${costUsd.toFixed(4)}</strong> / ${run.max_cost_usd.toFixed(2)} cap
          </div>
          {status === 'failed' && (
            <button
              type="button"
              className="btn btn-sm"
              onClick={() => (onDismiss ? onDismiss() : onFinishedRef.current())}
            >
              Dismiss
            </button>
          )}
        </div>
      </div>

      <div className="meter-track" style={{ height: 8, marginTop: 12 }}>
        <div
          className="meter-fill"
          style={{
            width: `${progress}%`,
            background: status === 'failed' ? 'var(--grade-d)' : status === 'completed' ? 'var(--grade-a)' : 'var(--accent)',
            transition: 'width 0.35s ease',
          }}
        />
      </div>

      <div
        className="stage-pipeline"
        style={isTierJob ? { gridTemplateColumns: 'repeat(2, minmax(0, 1fr))' } : undefined}
      >
        {stageMeta.map((st) => {
          const stState = stageStatus[st.key] || 'pending';
          return (
            <div key={st.key} className={`stage-pill ${stState}`}>
              <div style={{ fontWeight: 600 }}>{st.label}</div>
              <div style={{ fontSize: 11, opacity: 0.8, textTransform: 'capitalize' }}>{stState}</div>
            </div>
          );
        })}
      </div>

      {errorMsg && <div className="alert-banner error">{errorMsg}</div>}

      <div className="log-feed">
        {logs.map((line, i) => (
          <div key={i}>{line}</div>
        ))}
      </div>
    </section>
  );
}
