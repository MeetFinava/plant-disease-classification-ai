import { describe, expect, it } from 'vitest';
import { crops, diseases } from '../src/data/diseases.js';
import { translations } from '../src/data/translations.js';

const LANGUAGES = ['en', 'es', 'fr', 'hi'];

const shape = (value) =>
  value && typeof value === 'object'
    ? Object.fromEntries(Object.entries(value).map(([k, v]) => [k, shape(v)]))
    : typeof value;

describe('translations', () => {
  it.each(LANGUAGES)('%s has every string English has', (language) => {
    expect(shape(translations[language])).toEqual(shape(translations.en));
  });
});

describe('disease guide', () => {
  it('covers 14 crops and 26 diseases', () => {
    expect(Object.keys(crops)).toHaveLength(14);
    expect(Object.keys(diseases)).toHaveLength(26);
  });

  it('has a name, symptoms and action in every language', () => {
    for (const entry of [...Object.values(diseases)]) {
      for (const language of LANGUAGES) {
        expect(entry[language]).toHaveLength(3);
        expect(entry[language].every(Boolean)).toBe(true);
      }
    }
  });
});
