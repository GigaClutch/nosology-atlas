import { useEffect, useId, useRef, useState } from 'react';
import { createPortal } from 'react-dom';
import { BookOpen, Info, X } from 'lucide-react';
import { METRICS_CATALOG, type MetricId } from '../utils/metricsCatalog';

export interface LiveMetricRow {
  label: string;
  value: string;
  detail?: string;
}

interface MetricInfoProps {
  metricId: MetricId;
  /** Optional diagnosis- or atlas-specific live values displayed in the methodology modal */
  liveContextTitle?: string;
  liveRows?: LiveMetricRow[];
  size?: number;
}

/**
 * Accessible hover/focus `(i)` transparency trigger with instant popover
 * explaining WHAT a metric measures and HOW it is calculated, plus a
 * "More info & formula →" modal for complex metrics.
 */
export function MetricInfo({
  metricId,
  liveContextTitle,
  liveRows,
  size = 14,
}: MetricInfoProps) {
  const def = METRICS_CATALOG[metricId];
  const [openPopover, setOpenPopover] = useState(false);
  const [openModal, setOpenModal] = useState(false);
  const [popoverCoords, setPopoverCoords] = useState<{ top: number; left: number; placeAbove: boolean } | null>(null);
  const btnRef = useRef<HTMLButtonElement | null>(null);
  const closeTimerRef = useRef<number | null>(null);
  const tooltipId = useId();

  const clearTimer = () => {
    if (closeTimerRef.current !== null) {
      window.clearTimeout(closeTimerRef.current);
      closeTimerRef.current = null;
    }
  };

  const computePosition = () => {
    const el = btnRef.current;
    if (!el) return;
    const rect = el.getBoundingClientRect();
    const popWidth = 310;
    const margin = 12;
    const left = Math.max(
      margin,
      Math.min(window.innerWidth - popWidth - margin, rect.left + rect.width / 2 - popWidth / 2)
    );
    const spaceBelow = window.innerHeight - rect.bottom;
    const placeAbove = spaceBelow < 230 && rect.top > 220;
    const top = placeAbove ? rect.top - 8 : rect.bottom + 8;
    setPopoverCoords({ top, left, placeAbove });
  };

  const showPopover = () => {
    clearTimer();
    computePosition();
    setOpenPopover(true);
  };

  const scheduleHide = () => {
    clearTimer();
    closeTimerRef.current = window.setTimeout(() => {
      setOpenPopover(false);
    }, 160);
  };

  useEffect(() => {
    if (!openModal) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setOpenModal(false);
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [openModal]);

  useEffect(() => {
    return () => clearTimer();
  }, []);

  if (!def) return null;

  const canOpenDeep = def.hasDeepModal || Boolean(liveRows && liveRows.length > 0);

  return (
    <>
      <span
        className="metric-info-wrap"
        onMouseEnter={showPopover}
        onMouseLeave={scheduleHide}
      >
        <button
          ref={btnRef}
          type="button"
          className="metric-info-btn"
          aria-label={`Explain ${def.title}`}
          aria-describedby={openPopover ? tooltipId : undefined}
          onFocus={showPopover}
          onBlur={scheduleHide}
          onClick={(e) => {
            e.stopPropagation();
            if (canOpenDeep) {
              setOpenPopover(false);
              setOpenModal(true);
            } else {
              if (openPopover) setOpenPopover(false);
              else showPopover();
            }
          }}
        >
          <Info size={size} />
        </button>
      </span>

      {openPopover &&
        popoverCoords &&
        createPortal(
          <div
            id={tooltipId}
            role="tooltip"
            className={`metric-popover ${popoverCoords.placeAbove ? 'above' : 'below'}`}
            style={{ top: popoverCoords.top, left: popoverCoords.left }}
            onMouseEnter={clearTimer}
            onMouseLeave={scheduleHide}
            onClick={(e) => e.stopPropagation()}
          >
            <div className="metric-popover-title">{def.title}</div>
            <p className="metric-popover-body">{def.shortWhat}</p>
            <div className="metric-popover-section">
              <span className="metric-popover-label">How it’s calculated</span>
              <p className="metric-popover-calc">{def.shortFormula}</p>
            </div>
            <div className="metric-popover-caveat">{def.caveat}</div>
            {canOpenDeep && (
              <button
                type="button"
                className="metric-popover-more"
                onClick={(e) => {
                  e.stopPropagation();
                  setOpenPopover(false);
                  setOpenModal(true);
                }}
              >
                <BookOpen size={12} /> More info, formula &amp; live breakdown →
              </button>
            )}
          </div>,
          document.body
        )}

      {openModal &&
        createPortal(
          <div
            className="modal-backdrop no-print"
            role="dialog"
            aria-modal="true"
            aria-label={`${def.title} methodology`}
            onClick={() => setOpenModal(false)}
          >
            <div
              className="modal-card metric-modal-card"
              onClick={(e) => e.stopPropagation()}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 12, marginBottom: 10 }}>
                <div>
                  <div className="kv-label" style={{ marginBottom: 3 }}>
                    Metric Methodology &amp; Transparency
                  </div>
                  <h2 className="modal-title" style={{ margin: 0 }}>
                    {def.title}
                  </h2>
                </div>
                <button
                  type="button"
                  className="btn btn-icon"
                  onClick={() => setOpenModal(false)}
                  aria-label="Close methodology dialog"
                >
                  <X size={16} />
                </button>
              </div>

              <p style={{ fontSize: 13.5, color: 'var(--ink-secondary)', lineHeight: 1.6, margin: '0 0 14px' }}>
                {def.shortWhat}
              </p>

              {liveRows && liveRows.length > 0 && (
                <div className="metric-modal-box">
                  <div className="kv-label" style={{ marginBottom: 8 }}>
                    {liveContextTitle || 'Live Component Breakdown'}
                  </div>
                  <div className="metric-live-grid">
                    {liveRows.map((row) => (
                      <div key={row.label} className="metric-live-row">
                        <div>
                          <div style={{ fontWeight: 600, fontSize: 12.5 }}>{row.label}</div>
                          {row.detail && (
                            <div style={{ fontSize: 11.5, color: 'var(--muted)' }}>{row.detail}</div>
                          )}
                        </div>
                        <div style={{ fontFamily: 'var(--mono)', fontSize: 12.5, fontWeight: 600, color: 'var(--accent)', whiteSpace: 'nowrap' }}>
                          {row.value}
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              <div className="metric-modal-box">
                <div className="kv-label" style={{ marginBottom: 6 }}>Exact Formula &amp; Calculation</div>
                <pre className="metric-formula-pre">{def.detailedFormula || def.shortFormula}</pre>
              </div>

              {def.interpretationGuide && def.interpretationGuide.length > 0 && (
                <div className="metric-modal-box">
                  <div className="kv-label" style={{ marginBottom: 6 }}>Interpretation Guide</div>
                  <div style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
                    {def.interpretationGuide.map((item) => (
                      <div key={item.range} style={{ display: 'grid', gridTemplateColumns: '140px 1fr', gap: 10, fontSize: 12.5 }}>
                        <strong style={{ fontFamily: 'var(--mono)', fontSize: 11.5, color: 'var(--ink)' }}>
                          {item.range}
                        </strong>
                        <span style={{ color: 'var(--ink-secondary)', lineHeight: 1.45 }}>{item.meaning}</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {def.philosophicalCaveats && def.philosophicalCaveats.length > 0 && (
                <div className="metric-modal-box metric-modal-caveats">
                  <div className="kv-label" style={{ marginBottom: 6 }}>Epistemological &amp; Philosophical Caveats</div>
                  <ul style={{ margin: '0 0 0 18px', padding: 0, fontSize: 12.5, color: 'var(--ink-secondary)', lineHeight: 1.55 }}>
                    {def.philosophicalCaveats.map((c, idx) => (
                      <li key={idx} style={{ marginBottom: 5 }}>{c}</li>
                    ))}
                  </ul>
                </div>
              )}

              {def.dataSource && (
                <div style={{ fontSize: 11.5, color: 'var(--muted)', marginTop: 10 }}>
                  <strong>Data source:</strong> {def.dataSource}
                </div>
              )}

              <div style={{ display: 'flex', justifyContent: 'flex-end', marginTop: 16 }}>
                <button type="button" className="btn btn-primary btn-sm" onClick={() => setOpenModal(false)}>
                  Close
                </button>
              </div>
            </div>
          </div>,
          document.body
        )}
    </>
  );
}
