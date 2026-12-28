import { useState } from 'react';
import { X, Sparkles, AlertTriangle } from 'lucide-react';
import type { DiagnosisNode, HealthPayload, ResearchDepth } from '../types';

interface ResearchModalProps {
  diagnosis: DiagnosisNode;
  health: HealthPayload | null;
  hasExistingRun: boolean;
  onClose: () => void;
  onLaunch: (opts: {
    depth: ResearchDepth;
    max_cost_usd: number;
    start_from_stage?: 'discovery' | 'extraction' | 'analysis' | 'synthesis' | 'audit';
    include_tiers?: boolean;
  }) => Promise<void>;
}

export function ResearchModal({
  diagnosis,
  health,
  hasExistingRun,
  onClose,
  onLaunch,
}: ResearchModalProps) {
  const [depth, setDepth] = useState<ResearchDepth>('standard');
  const [maxCost, setMaxCost] = useState<number>(health?.defaults.standard_max_cost_usd ?? 1.0);
  const [startStage, setStartStage] = useState<'full' | 'analysis' | 'synthesis' | 'audit'>('full');
  const [includeTiers, setIncludeTiers] = useState<boolean>(false);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState('');

  const handleDepthChange = (next: ResearchDepth) => {
    setDepth(next);
    setMaxCost(
      next === 'deep'
        ? (health?.defaults.deep_max_cost_usd ?? 3.5)
        : (health?.defaults.standard_max_cost_usd ?? 1.0)
    );
  };

  const handleSubmit = async () => {
    setError('');
    setSubmitting(true);
    try {
      await onLaunch({
        depth,
        max_cost_usd: maxCost,
        start_from_stage: startStage === 'full' ? undefined : startStage,
        include_tiers: includeTiers,
      });
      onClose();
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to start research run.');
      setSubmitting(false);
    }
  };

  const llmConfigured = health?.llm_configured ?? false;

  return (
    <div className="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="research-modal-title">
      <div className="modal-card">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 6 }}>
          <h2 id="research-modal-title" className="modal-title" style={{ margin: 0 }}>
            Research {diagnosis.short_name}
          </h2>
          <button type="button" className="btn btn-icon" onClick={onClose} aria-label="Close dialog">
            <X size={16} />
          </button>
        </div>
        <p style={{ margin: '0 0 14px', fontSize: 13, color: 'var(--muted)' }}>
          Launches Agents 2–6 to build the separate <strong>Main Executive Hub</strong>, <strong>Bibliography</strong>,
          <strong> Data Analysis</strong>, and <strong>Base Audit</strong> pages. Novice, Intermediate, and Expert
          explanation pages can be generated on demand afterward with a single click.
        </p>

        {!llmConfigured && (
          <div className="alert-banner warn" style={{ display: 'flex', gap: 10, alignItems: 'flex-start' }}>
            <AlertTriangle size={18} style={{ flexShrink: 0, marginTop: 2 }} />
            <div>
              <strong>LLM API key not configured yet.</strong> Copy <code>.env.example</code> to{' '}
              <code>.env</code> in the project root, set your <code>ANTHROPIC_API_KEY</code> (or configure
              OpenAI / Gemini / local Ollama), and restart the local server.
            </div>
          </div>
        )}

        <div className="depth-cards">
          <button
            type="button"
            className={`depth-option ${depth === 'standard' ? 'selected' : ''}`}
            onClick={() => handleDepthChange('standard')}
          >
            <div style={{ fontWeight: 700, fontSize: 14, marginBottom: 4 }}>Standard Core Hub</div>
            <div style={{ fontSize: 12, color: 'var(--muted)', lineHeight: 1.45 }}>
              ~42 papers across 6 tracks (OpenAlex, NCBI PubMed/PMC, SEP), Executive Hub + Bibliography + Data Analysis.
            </div>
            <div style={{ fontFamily: 'var(--mono)', fontSize: 11.5, marginTop: 8, color: 'var(--accent)' }}>
              Est. ~40–70s · ~$0.15–$0.35
            </div>
          </button>

          <button
            type="button"
            className={`depth-option ${depth === 'deep' ? 'selected' : ''}`}
            onClick={() => handleDepthChange('deep')}
          >
            <div style={{ fontWeight: 700, fontSize: 14, marginBottom: 4 }}>Deep Core Hub</div>
            <div style={{ fontSize: 12, color: 'var(--muted)', lineHeight: 1.45 }}>
              ~84 papers, expanded open-access PMC full-text XML parsing &amp; deeper cross-discipline citation resolution.
            </div>
            <div style={{ fontFamily: 'var(--mono)', fontSize: 11.5, marginTop: 8, color: 'var(--accent)' }}>
              Est. ~2–3 min · ~$0.75–$1.50
            </div>
          </button>
        </div>

        <label
          style={{
            display: 'flex',
            alignItems: 'flex-start',
            gap: 8,
            fontSize: 12.5,
            marginTop: 10,
            padding: '10px 12px',
            border: '1px solid var(--border)',
            borderRadius: 8,
            background: 'var(--bg)',
            cursor: 'pointer',
          }}
        >
          <input
            type="checkbox"
            checked={includeTiers}
            onChange={(e) => setIncludeTiers(e.target.checked)}
            style={{ marginTop: 2 }}
          />
          <span>
            <strong>Also generate all 3 reading-level pages now</strong>{' '}
            <span style={{ color: 'var(--muted)' }}>
              (Novice, Intermediate, Expert — unchecked by default so you only generate the tiers you need)
            </span>
          </span>
        </label>

        <div style={{ display: 'grid', gridTemplateColumns: hasExistingRun ? '1fr 1fr' : '1fr', gap: 12, marginTop: 12 }}>
          <label style={{ display: 'flex', flexDirection: 'column', gap: 5, fontSize: 12.5 }}>
            <span style={{ fontWeight: 600 }}>Hard Budget Cap (USD)</span>
            <input
              type="number"
              className="input-field"
              step="0.25"
              min="0.25"
              max="25"
              value={maxCost}
              onChange={(e) => setMaxCost(Number(e.target.value) || 1.0)}
            />
          </label>

          {hasExistingRun && (
            <label style={{ display: 'flex', flexDirection: 'column', gap: 5, fontSize: 12.5 }}>
              <span style={{ fontWeight: 600 }}>Pipeline Entry Stage</span>
              <select
                className="select-field"
                value={startStage}
                onChange={(e) => setStartStage(e.target.value as typeof startStage)}
              >
                <option value="full">Full Pipeline (Re-discover papers)</option>
                <option value="analysis">From Agent 5 (Reuse extractions)</option>
                <option value="synthesis">From Agent 4 (Re-synthesize + Audit)</option>
                <option value="audit">From Agent 6 (Re-audit only)</option>
              </select>
            </label>
          )}
        </div>

        {health && (
          <div style={{ marginTop: 12, fontSize: 11.5, color: 'var(--muted)' }}>
            Active provider: <strong>{health.llm_provider}</strong> · Extraction:{' '}
            <code>{health.models.fast}</code> · Synthesis: <code>{health.models.synthesis}</code> · Audit:{' '}
            <code>{health.models.audit}</code>
          </div>
        )}

        {error && <div className="alert-banner error">{error}</div>}

        <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 8, marginTop: 18 }}>
          <button type="button" className="btn" onClick={onClose}>
            Cancel
          </button>
          <button
            type="button"
            className="btn btn-primary"
            disabled={!llmConfigured || submitting}
            onClick={handleSubmit}
          >
            <Sparkles size={15} />
            {submitting ? 'Launching…' : 'Launch Core Research'}
          </button>
        </div>
      </div>
    </div>
  );
}
