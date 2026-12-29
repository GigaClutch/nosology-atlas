import React from 'react';

export interface CitationDisplayContextValue {
  mode: 'superscript' | 'id';
  citationsIndex: Record<string, { title?: string; authors?: string[]; year?: number | null; venue?: string }>;
  numberMap: Map<string, number>;
}

export const CitationDisplayContext = React.createContext<CitationDisplayContextValue>({
  mode: 'id',
  citationsIndex: {},
  numberMap: new Map(),
});
