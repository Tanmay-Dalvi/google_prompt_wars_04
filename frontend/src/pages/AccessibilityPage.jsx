import React, { useState } from 'react';
import { useApp } from '../context/AppContext';
import AccessibilityPanel from '../components/AccessibilityPanel';
import LanguageSelector from '../components/LanguageSelector';

export default function AccessibilityPage() {
  const { stadiums, selectedStadium, setSelectedStadium, t } = useApp();
  const [textSize, setTextSize] = useState('normal'); // normal, large, x-large

  const sizeClasses = {
    'normal': 'text-base',
    'large': 'text-xl',
    'x-large': 'text-2xl'
  };

  return (
    <main id="main-content" role="main" className={`flex-1 p-4 md:p-8 max-w-5xl mx-auto w-full ${sizeClasses[textSize]}`}>
      <h1 className="text-4xl font-display font-bold text-white mb-2">{t('accessibility')} Center</h1>
      <p className="text-gray-300 mb-8">We are committed to making FIFA World Cup 2026 accessible to everyone.</p>

      <div className="bg-navy-card p-6 rounded-xl border border-blue-500/30 mb-8 flex flex-wrap gap-6 items-end">
        <div>
          <label className="block text-sm font-bold text-gray-300 mb-2">Select Stadium</label>
          <select 
            value={selectedStadium} 
            onChange={(e) => setSelectedStadium(e.target.value)}
            className="bg-navy border border-gray-600 rounded p-3 text-white focus:border-blue-400 min-w-[250px]"
          >
            {stadiums.map(s => <option key={s.id} value={s.id}>{s.name}</option>)}
          </select>
        </div>
        
        <div>
          <label className="block text-sm font-bold text-gray-300 mb-2">Preferred Language</label>
          <div className="bg-navy border border-gray-600 rounded p-2">
            <LanguageSelector />
          </div>
        </div>

        <div>
          <label className="block text-sm font-bold text-gray-300 mb-2">Text Size</label>
          <div className="flex bg-navy rounded border border-gray-600 overflow-hidden">
            <button onClick={() => setTextSize('normal')} className={`px-4 py-2 ${textSize==='normal'?'bg-blue-600 text-white':'text-gray-400'}`}>A</button>
            <button onClick={() => setTextSize('large')} className={`px-4 py-2 text-lg ${textSize==='large'?'bg-blue-600 text-white':'text-gray-400'}`}>A</button>
            <button onClick={() => setTextSize('x-large')} className={`px-4 py-2 text-xl font-bold ${textSize==='x-large'?'bg-blue-600 text-white':'text-gray-400'}`}>A</button>
          </div>
        </div>
      </div>

      <AccessibilityPanel />
      
      <div className="mt-8 bg-blue-900/20 border border-blue-800 p-6 rounded-xl">
        <h2 className="text-2xl font-bold text-white mb-4">Request Additional Assistance</h2>
        <p className="text-gray-300 mb-4">If you require services not listed here (like ASL interpreters or specific dietary accommodations), please contact our accessibility team at least 48 hours before your match.</p>
        <button className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-3 px-6 rounded-lg shadow-lg">
          Contact Accessibility Team
        </button>
      </div>
    </main>
  );
}
