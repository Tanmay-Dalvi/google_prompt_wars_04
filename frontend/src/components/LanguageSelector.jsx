import React from 'react';
import { useApp } from '../context/AppContext';

const LANGUAGES = [
  { code: 'en', label: '🇺🇸 English' },
  { code: 'es', label: '🇪🇸 Español' },
  { code: 'fr', label: '🇫🇷 Français' },
  { code: 'ar', label: '🇸🇦 العربية' },
  { code: 'pt', label: '🇧🇷 Português' }
];

export default function LanguageSelector() {
  const { language, setLanguage } = useApp();
  
  return (
    <select 
      value={language}
      onChange={(e) => setLanguage(e.target.value)}
      aria-label="Select language"
      className="bg-navy-card text-white border border-gray-600 rounded px-2 py-1 focus:outline-none focus:border-gold cursor-pointer"
    >
      {LANGUAGES.map(lang => (
        <option key={lang.code} value={lang.code}>{lang.label}</option>
      ))}
    </select>
  );
}
