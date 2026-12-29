import { createContext, useContext, useEffect, useMemo, useState } from 'react';
import { translations } from './data/translations.js';

export const LANGUAGES = { en: 'English', es: 'Español', fr: 'Français', hi: 'हिन्दी' };

const LanguageContext = createContext(null);
const STORAGE_KEY = 'leafcheck-language';

function initialLanguage() {
  const saved = localStorage.getItem(STORAGE_KEY);
  if (saved in LANGUAGES) return saved;
  const browser = navigator.language.slice(0, 2);
  return browser in LANGUAGES ? browser : 'en';
}

export function LanguageProvider({ children }) {
  const [language, setLanguage] = useState(initialLanguage);

  useEffect(() => {
    localStorage.setItem(STORAGE_KEY, language);
    document.documentElement.lang = language;
  }, [language]);

  const value = useMemo(() => ({ language, setLanguage, t: translations[language] }), [language]);
  return <LanguageContext.Provider value={value}>{children}</LanguageContext.Provider>;
}

export const useLanguage = () => useContext(LanguageContext);
