import React, { useState } from 'react';
import { useApp } from '../context/AppContext';
import ChatAssistant from '../components/ChatAssistant';
import StadiumMap from '../components/StadiumMap';
import CrowdHeatmap from '../components/CrowdHeatmap';
import TransportAdvisor from '../components/TransportAdvisor';
import AccessibilityPanel from '../components/AccessibilityPanel';

export default function FanAssistant() {
  const { stadiums, selectedStadium, setSelectedStadium, isStadiumsLoading, stadiumsError, t } = useApp();
  const [activeTab, setActiveTab] = useState('map'); // map, crowd, transport
  const [showAda, setShowAda] = useState(false);

  return (
    <main id="main-content" role="main" className="flex-1 p-4 md:p-6 max-w-7xl mx-auto w-full">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center mb-6 gap-4">
        <div>
          <h1 className="text-3xl font-display font-bold text-white">{t('fan_assistant')}</h1>
          <p className="text-gray-400">{t('powered_by_ai')}</p>
        </div>
        <div className="flex items-center gap-4">
          <button 
            onClick={() => setShowAda(!showAda)}
            className={`px-4 py-2 rounded font-medium transition-colors ${showAda ? 'bg-blue-600 text-white' : 'bg-navy-card border border-gray-600 text-gray-300 hover:text-white'}`}
          >
            ♿ {t('accessibility')}
          </button>
          <select 
            value={selectedStadium} 
            onChange={(e) => setSelectedStadium(e.target.value)}
            disabled={isStadiumsLoading || stadiums.length === 0}
            className="bg-navy-card border border-gold rounded-lg p-2 text-white font-medium focus:outline-none"
            aria-label="Select Stadium"
          >
            <option value="" disabled>{t('stadium_select')}</option>
            {stadiums.map(s => <option key={s.id} value={s.id}>{s.name} ({s.city})</option>)}
          </select>
        </div>
      </div>
      {stadiumsError ? <p className="mb-4 text-sm text-red-400">{stadiumsError}</p> : null}

      {showAda && <AccessibilityPanel />}

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 mt-6">
        <div className="lg:col-span-5 h-full">
          <ChatAssistant />
        </div>
        <div className="lg:col-span-7 flex flex-col gap-6">
          <div className="flex bg-navy-card rounded-lg p-1 border border-gray-800">
            <button className={`flex-1 py-2 text-sm font-medium rounded ${activeTab === 'map' ? 'bg-navy text-gold shadow' : 'text-gray-400 hover:text-white'}`} onClick={() => setActiveTab('map')}>Stadium Map</button>
            <button className={`flex-1 py-2 text-sm font-medium rounded ${activeTab === 'crowd' ? 'bg-navy text-gold shadow' : 'text-gray-400 hover:text-white'}`} onClick={() => setActiveTab('crowd')}>{t('crowd_density')}</button>
            <button className={`flex-1 py-2 text-sm font-medium rounded ${activeTab === 'transport' ? 'bg-navy text-gold shadow' : 'text-gray-400 hover:text-white'}`} onClick={() => setActiveTab('transport')}>{t('transport_advisor')}</button>
          </div>
          
          <div className="flex-1 bg-navy-card rounded-xl border border-gray-800 min-h-[400px]">
            {activeTab === 'map' && <div className="p-4 h-full flex flex-col justify-center items-center"><StadiumMap /></div>}
            {activeTab === 'crowd' && <CrowdHeatmap />}
            {activeTab === 'transport' && <div className="p-4"><TransportAdvisor /></div>}
          </div>
        </div>
      </div>
    </main>
  );
}
