import React from 'react';
import type { DiagnosisStatus, EpistemicTier, RelationshipType } from '../types';

export const CLUSTER_META: Record<string, { label: string; color: string }> = {
  mood: { label: 'Mood', color: '#3b6ea5' },
  anxiety: { label: 'Anxiety', color: '#4f8c7a' },
  trauma_stress: { label: 'Trauma & Stress', color: '#b55d47' },
  neurodevelopmental: { label: 'Neurodevelopmental', color: '#c08538' },
  psychotic: { label: 'Psychotic Spectrum', color: '#8a4f63' },
  obsessive_compulsive: { label: 'Obsessive-Compulsive', color: '#58789e' },
  personality: { label: 'Personality', color: '#9c6848' },
  substance_addictive: { label: 'Substance & Addictive', color: '#6b7e4e' },
  eating_feeding: { label: 'Eating & Feeding', color: '#b87664' },
  somatic_dissociative: { label: 'Somatic & Dissociative', color: '#5d848d' },
  sleep_wake: { label: 'Sleep-Wake', color: '#4d6580' },
  neurocognitive: { label: 'Neurocognitive', color: '#78736a' },
  impulse_disruptive: { label: 'Impulse & Disruptive', color: '#a8693e' },
  contested_emerging: { label: 'Contested / Emerging', color: '#c48a28' },
  historical: { label: 'Historical Construct', color: '#7e6f63' },
};

export const DISCIPLINE_META: Record<string, { label: string; short: string; color: string }> = {
  psychiatry: { label: 'Psychiatry & Medicine', short: 'Psychiatry', color: '#346399' },
  clinical_psychology: { label: 'Clinical Psychology', short: 'Clin. Psych', color: '#3f846b' },
  neuroscience_genetics: { label: 'Neuroscience & Genetics', short: 'Neuro/Gen', color: '#4a7a96' },
  sociology_anthropology: { label: 'Sociology & Anthropology', short: 'Soc/Anthro', color: '#b86246' },
  philosophy_of_psychiatry: { label: 'Philosophy of Psychiatry', short: 'Philosophy', color: '#8a6b43' },
  epidemiology_public_health: { label: 'Epidemiology & Public Health', short: 'Epidemiology', color: '#5d7c52' },
  lived_experience_critical: { label: 'Lived Experience & Critical', short: 'Lived/Crit', color: '#9e545d' },
};

export const STATUS_LABELS: Record<DiagnosisStatus, string> = {
  core_dsm_icd: 'DSM-5-TR / ICD-11 Core',
  contested_emerging: 'Contested / Emerging',
  historical: 'Historical Construct',
};

export const RELATIONSHIP_LABELS: Record<RelationshipType, string> = {
  COMORBID_WITH: 'Comorbid with',
  SYMPTOM_OVERLAP: 'Symptom overlap',
  SPECTRUM_OF: 'Spectrum / continuum',
  SUBTYPE_OF: 'Subtype / specifier',
  DIFFERENTIAL_BOUNDARY: 'Differential boundary',
  HISTORICAL_PREDECESSOR: 'Historical lineage',
};

export const EPISTEMIC_TIER_META: Record<EpistemicTier, { label: string; color: string }> = {
  mainstream_consensus: { label: 'Mainstream Consensus', color: '#3b7a5e' },
  active_debate: { label: 'Active Scientific Debate', color: '#35669c' },
  heterodox_minority: { label: 'Heterodox Minority', color: '#b87a28' },
  fringe_or_discredited: { label: 'Fringe / Speculative / Discredited', color: '#b04b43' },
  historical: { label: 'Historical Framing', color: '#7a6c60' },
};

export function formatStudyDesign(raw: string): string {
  return raw
    .replace(/_/g, ' ')
    .replace(/\brct\b/gi, 'RCT')
    .replace(/\bgwas\b/gi, 'GWAS')
    .replace(/\b\w/g, (c) => c.toUpperCase());
}

/**
 * Lightweight, safe Markdown-to-React renderer supporting paragraphs, headings, bold/italic,
 * bullet lists, and interactive clickable `[P-XXXXXXXXXX]` paper citations.
 */
export function RichMarkdown({
  text,
  onCiteClick,
}: {
  text: string;
  onCiteClick?: (paperId: string) => void;
}) {
  if (!text) return null;

  const renderInline = (line: string, keyPrefix: string): React.ReactNode[] => {
    // Split on citations [P-XXXX], **bold**, and *italic*
    const tokenRegex = /(\[P-[A-Z0-9]{6,16}\]|\*\*[^*]+\*\*|\*[^*]+\*)/g;
    const parts = line.split(tokenRegex);
    return parts.map((part, idx) => {
      const k = `${keyPrefix}-${idx}`;
      if (/^\[P-[A-Z0-9]{6,16}\]$/.test(part)) {
        const pid = part.slice(1, -1);
        return (
          <button
            key={k}
            type="button"
            className="cite-btn"
            title={`Inspect verified source ${pid}`}
            onClick={() => onCiteClick?.(pid)}
          >
            {pid}
          </button>
        );
      }
      if (part.startsWith('**') && part.endsWith('**')) {
        return <strong key={k}>{part.slice(2, -2)}</strong>;
      }
      if (part.startsWith('*') && part.endsWith('*')) {
        return <em key={k}>{part.slice(1, -1)}</em>;
      }
      return <React.Fragment key={k}>{part}</React.Fragment>;
    });
  };

  const blocks = text.split(/\n{2,}/).filter((b) => b.trim().length > 0);
  return (
    <div className="prose">
      {blocks.map((block, bIdx) => {
        const trimmed = block.trim();
        if (trimmed.startsWith('### ')) {
          return <h4 key={bIdx}>{renderInline(trimmed.slice(4), `h4-${bIdx}`)}</h4>;
        }
        if (trimmed.startsWith('## ')) {
          return <h3 key={bIdx}>{renderInline(trimmed.slice(3), `h3-${bIdx}`)}</h3>;
        }
        const lines = trimmed.split('\n');
        const isList = lines.every((l) => /^\s*[-*•]\s+/.test(l));
        if (isList) {
          return (
            <ul key={bIdx}>
              {lines.map((l, li) => (
                <li key={li}>
                  {renderInline(l.replace(/^\s*[-*•]\s+/, ''), `li-${bIdx}-${li}`)}
                </li>
              ))}
            </ul>
          );
        }
        return <p key={bIdx}>{renderInline(lines.join(' '), `p-${bIdx}`)}</p>;
      })}
    </div>
  );
}
