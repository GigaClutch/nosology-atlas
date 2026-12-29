import type {
  DiagnosisStatus,
  DocStatus,
  DocType,
  EpistemicApproach,
  EpistemicTier,
  PaperRecord,
  RelationshipType,
} from '../types';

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

export interface TaxonomyMetaEntry {
  label: string;
  short: string;
  color: string;
  approach?: EpistemicApproach;
}

export const APPROACH_ORDER: EpistemicApproach[] = [
  'biological',
  'psychological',
  'social',
  'philosophical',
];

export const APPROACH_META: Record<EpistemicApproach, { label: string; short: string; color: string; description: string }> = {
  biological: {
    label: 'Biological & Biomedical',
    short: 'Biological',
    color: '#2e5f8f',
    description: 'Psychiatry, Neuroscience, Genetics & Genomics, Psychopharmacology',
  },
  psychological: {
    label: 'Psychological',
    short: 'Psychological',
    color: '#2f7c62',
    description: 'Clinical, Cognitive & Affective, and Developmental Psychology',
  },
  social: {
    label: 'Social & Population',
    short: 'Social',
    color: '#b4623c',
    description: 'Epidemiology, Public Health, Sociology, Anthropology, History of Psychiatry',
  },
  philosophical: {
    label: 'Philosophical & Critical',
    short: 'Philosophical',
    color: '#7c5385',
    description: 'Philosophy of Psychiatry, Phenomenology, Bioethics & Law, Critical Psychiatry, Lived Experience',
  },
};

export const DISCIPLINE_META: Record<string, TaxonomyMetaEntry> = {
  // Biological & Biomedical
  psychiatry: { label: 'Psychiatry & Nosology', short: 'Psychiatry', color: '#2b5c8f', approach: 'biological' },
  neuroscience: { label: 'Neuroscience & Neuroimaging', short: 'Neuroscience', color: '#3b7499', approach: 'biological' },
  genetics: { label: 'Genetics & Genomics', short: 'Genetics', color: '#4d65a8', approach: 'biological' },
  psychopharmacology: { label: 'Psychopharmacology', short: 'Psychopharm', color: '#297a8a', approach: 'biological' },

  // Psychological
  clinical_psychology: { label: 'Clinical Psychology & Psychotherapy', short: 'Clin. Psych', color: '#2e7d63', approach: 'psychological' },
  cognitive_psychology: { label: 'Cognitive & Affective Psychology', short: 'Cog. Psych', color: '#4a8e72', approach: 'psychological' },
  developmental_psychology: { label: 'Developmental Psychology', short: 'Dev. Psych', color: '#3c8c84', approach: 'psychological' },

  // Social & Population
  epidemiology: { label: 'Epidemiology & Biostatistics', short: 'Epidemiology', color: '#6b8247', approach: 'social' },
  public_health: { label: 'Public & Global Mental Health', short: 'Public Health', color: '#8f7d3a', approach: 'social' },
  sociology: { label: 'Sociology of Health & Medicine', short: 'Sociology', color: '#b56141', approach: 'social' },
  anthropology: { label: 'Cultural & Medical Anthropology', short: 'Anthropology', color: '#c47b3a', approach: 'social' },
  history_of_psychiatry: { label: 'History of Psychiatry & Medicine', short: 'History', color: '#8f6c4f', approach: 'social' },

  // Philosophical & Critical
  philosophy_of_psychiatry: { label: 'Philosophy of Psychiatry', short: 'Philosophy', color: '#7a528a', approach: 'philosophical' },
  phenomenology: { label: 'Phenomenology & Hermeneutics', short: 'Phenomenology', color: '#8f597d', approach: 'philosophical' },
  bioethics_law: { label: 'Bioethics & Mental Health Law', short: 'Bioethics/Law', color: '#635c96', approach: 'philosophical' },
  critical_psychiatry: { label: 'Critical Psychiatry & Medicalization', short: 'Critical Psych', color: '#a3495c', approach: 'philosophical' },
  lived_experience: { label: 'Lived Experience & Mad Studies', short: 'Lived Exp.', color: '#b0566b', approach: 'philosophical' },
};

/** Fallback display metadata for legacy Phase 2 core_tables.json perspective keys until regenerated. */
export const LEGACY_DISCIPLINE_META: Record<string, TaxonomyMetaEntry> = {
  neuroscience_genetics: { label: 'Neuroscience & Genetics', short: 'Neuro/Gen', color: '#4a7a96', approach: 'biological' },
  sociology_anthropology: { label: 'Sociology & Anthropology', short: 'Soc/Anthro', color: '#b86246', approach: 'social' },
  epidemiology_public_health: { label: 'Epidemiology & Public Health', short: 'Epidem/PH', color: '#5d7c52', approach: 'social' },
  lived_experience_critical: { label: 'Lived Experience & Critical', short: 'Lived/Crit', color: '#9e545d', approach: 'philosophical' },
};

export function getDisciplineMeta(key: string): TaxonomyMetaEntry {
  return (
    DISCIPLINE_META[key] ||
    LEGACY_DISCIPLINE_META[key] || {
      label: key.replace(/_/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase()),
      short: key.replace(/_/g, ' '),
      color: '#6b7280',
      approach: 'biological',
    }
  );
}

export function getApproachForDiscipline(key: string): EpistemicApproach {
  if (key in APPROACH_META) return key as EpistemicApproach;
  return getDisciplineMeta(key).approach || 'biological';
}

export function getTaxonomyMeta(key: string, level: 'approach' | 'discipline'): TaxonomyMetaEntry {
  if (level === 'approach') {
    const app = APPROACH_META[key as EpistemicApproach];
    if (app) return app;
  }
  return getDisciplineMeta(key);
}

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

export function docPageHref(diagnosisId: string, page: DocType): string {
  const base = `#/diagnosis/${encodeURIComponent(diagnosisId)}`;
  return page === 'main' ? base : `${base}/${page}`;
}

export function statusDotClass(status: DocStatus | undefined): string {
  switch (status) {
    case 'ready':
      return 'doc-dot ready';
    case 'preliminary':
      return 'doc-dot preliminary';
    case 'generating':
      return 'doc-dot generating';
    case 'stale':
      return 'doc-dot stale';
    case 'failed':
      return 'doc-dot failed';
    default:
      return 'doc-dot empty';
  }
}

export function downloadTextFile(filename: string, content: string, mime = 'text/markdown;charset=utf-8'): void {
  const blob = new Blob([content], { type: mime });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

export function buildBibTeX(papers: PaperRecord[]): string {
  return papers
    .map((p) => {
      const key = p.id.replace(/[^a-zA-Z0-9]/g, '');
      const authors = p.authors.length ? p.authors.join(' and ') : 'Unknown';
      const fields = [
        `  title = {${p.title.replace(/[{}]/g, '')}}`,
        `  author = {${authors.replace(/[{}]/g, '')}}`,
        p.year ? `  year = {${p.year}}` : null,
        p.venue ? `  journal = {${p.venue.replace(/[{}]/g, '')}}` : null,
        p.doi ? `  doi = {${p.doi}}` : null,
        p.url ? `  url = {${p.url}}` : null,
        `  note = {Nosology Atlas ID: ${p.id}; Discipline: ${p.primary_discipline}}`,
      ].filter(Boolean);
      return `@article{${key},\n${fields.join(',\n')}\n}`;
    })
    .join('\n\n');
}

export interface ResolvedPaperLink {
  label: string;
  href: string;
  kind: 'oa' | 'pubmed' | 'doi' | 'source';
}

export function normalizeExternalUrl(raw: string): string {
  const s = (raw || '').trim();
  if (!s) return '';
  if (s.startsWith('http://dx.doi.org/')) return 'https://doi.org/' + s.slice('http://dx.doi.org/'.length);
  if (s.startsWith('https://dx.doi.org/')) return 'https://doi.org/' + s.slice('https://dx.doi.org/'.length);
  if (s.startsWith('http://doi.org/')) return 'https://doi.org/' + s.slice('http://doi.org/'.length);
  if (s.startsWith('http://europepmc.org/')) return 'https://europepmc.org/' + s.slice('http://europepmc.org/'.length);
  if (s.startsWith('http://pubmed.ncbi.nlm.nih.gov/')) {
    return 'https://pubmed.ncbi.nlm.nih.gov/' + s.slice('http://pubmed.ncbi.nlm.nih.gov/'.length);
  }
  if (s.startsWith('http://pmc.ncbi.nlm.nih.gov/') || s.startsWith('http://www.ncbi.nlm.nih.gov/pmc/')) {
    return s.replace(/^http:\/\//, 'https://');
  }
  if (s.startsWith('http://plato.stanford.edu/')) return 'https://plato.stanford.edu/' + s.slice('http://plato.stanford.edu/'.length);
  return s;
}

export function resolvePaperLinks(paper: {
  doi?: string;
  pmid?: string;
  pmcid?: string;
  url?: string;
  open_access_url?: string;
}): ResolvedPaperLink[] {
  const links: ResolvedPaperLink[] = [];
  const seen = new Set<string>();
  const pushLink = (label: string, href: string, kind: ResolvedPaperLink['kind']) => {
    const clean = normalizeExternalUrl(href);
    if (!clean || (!clean.startsWith('https://') && !clean.startsWith('http://'))) return;
    if (seen.has(clean)) return;
    seen.add(clean);
    links.push({ label, href: clean, kind });
  };

  const pmcid = (paper.pmcid || '').trim();
  const pmid = (paper.pmid || '').trim();
  const doiRaw = (paper.doi || '').trim().replace(/^https?:\/\/(dx\.)?doi\.org\//i, '');

  if (pmcid) {
    const normPmc = pmcid.toUpperCase().startsWith('PMC') ? pmcid.toUpperCase() : `PMC${pmcid}`;
    pushLink('PMC Full Text', `https://pmc.ncbi.nlm.nih.gov/articles/${normPmc}/`, 'oa');
  } else if (paper.open_access_url) {
    pushLink('Open Access', paper.open_access_url, 'oa');
  }

  if (pmid) {
    pushLink('PubMed', `https://pubmed.ncbi.nlm.nih.gov/${pmid}/`, 'pubmed');
  }

  if (doiRaw) {
    pushLink('DOI', `https://doi.org/${doiRaw}`, 'doi');
  }

  if (links.length === 0 && paper.url) {
    const norm = normalizeExternalUrl(paper.url);
    let label = 'Source';
    if (norm.includes('plato.stanford.edu')) label = 'SEP Entry';
    else if (norm.includes('pubmed.ncbi.nlm.nih.gov')) label = 'PubMed';
    else if (norm.includes('europepmc.org')) label = 'Europe PMC';
    else if (norm.includes('doi.org/')) label = 'DOI';
    pushLink(label, norm, 'source');
  }

  return links;
}
