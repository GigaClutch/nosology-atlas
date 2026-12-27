import { useState } from 'react';
import { X, Plus } from 'lucide-react';
import { addDiagnosisViaAgent } from '../api';
import type { DiagnosisNode, HealthPayload } from '../types';

interface AddDiagnosisModalProps {
  health: HealthPayload | null;
  onClose: () => void;
  onAdded: (node: DiagnosisNode) => void;
}

export function AddDiagnosisModal({ health, onClose, onAdded }: AddDiagnosisModalProps) {
  const [name, setName] = useState('');
  const [notes, setNotes] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!name.trim()) return;
    setError('');
    setLoading(true);
    try {
      const res = await addDiagnosisViaAgent(name.trim(), notes.trim());
      onAdded(res.diagnosis);
      onClose();
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Agent 1 expansion failed.');
      setLoading(false);
    }
  };

  return (
    <div className="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="add-diag-title">
      <div className="modal-card">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
          <h2 id="add-diag-title" className="modal-title" style={{ margin: 0 }}>
            Add Condition via Agent 1
          </h2>
          <button type="button" className="btn btn-icon" onClick={onClose} aria-label="Close">
            <X size={16} />
          </button>
        </div>
        <p style={{ margin: '0 0 14px', fontSize: 13, color: 'var(--muted)' }}>
          Enter any psychiatric diagnosis, contested/emerging construct (e.g. <em>Rejection Sensitive Dysphoria</em>,{' '}
          <em>Hikikomori</em>), or historical construct (e.g. <em>Drapetomania</em>). Agent 1 will classify its
          nosology status, rank its prevalence, and link comorbidities into the Atlas.
        </p>

        {!health?.llm_configured && (
          <div className="alert-banner warn">
            Configure an API key in <code>.env</code> to enable live Agent 1 catalog expansion.
          </div>
        )}

        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
          <label style={{ display: 'flex', flexDirection: 'column', gap: 5, fontSize: 13 }}>
            <span style={{ fontWeight: 600 }}>Condition or Construct Name</span>
            <input
              className="input-field"
              placeholder="e.g. Hikikomori, Cycloid Psychosis, Cotard Delusion…"
              value={name}
              onChange={(e) => setName(e.target.value)}
              required
            />
          </label>
          <label style={{ display: 'flex', flexDirection: 'column', gap: 5, fontSize: 13 }}>
            <span style={{ fontWeight: 600 }}>Context Notes (optional)</span>
            <textarea
              className="input-field"
              rows={3}
              placeholder="Optional framing, culture-bound context, or historical period…"
              value={notes}
              onChange={(e) => setNotes(e.target.value)}
            />
          </label>
          {error && <div className="alert-banner error">{error}</div>}
          <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 8, marginTop: 6 }}>
            <button type="button" className="btn" onClick={onClose}>
              Cancel
            </button>
            <button
              type="submit"
              className="btn btn-primary"
              disabled={!health?.llm_configured || loading || name.trim().length < 2}
            >
              <Plus size={15} />
              {loading ? 'Mapping via Agent 1…' : 'Classify & Add to Atlas'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
