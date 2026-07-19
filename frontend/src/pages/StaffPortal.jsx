import React, { useEffect, useState } from 'react';
import { useApp } from '../context/AppContext';
import VolunteerBriefing from '../components/VolunteerBriefing';
import IncidentReporter from '../components/IncidentReporter';
import CrowdHeatmap from '../components/CrowdHeatmap';
import ChatAssistant from '../components/ChatAssistant';

export default function StaffPortal() {
  const { stadiums, selectedStadium, setSelectedStadium, isStadiumsLoading, stadiumsError, userRole, t } = useApp();
  const [activeTab, setActiveTab] = useState(userRole === 'volunteer' ? 'briefing' : 'incident');

  useEffect(() => {
    if (userRole === 'volunteer') {
      setActiveTab('briefing');
    }
  }, [userRole]);

  return (
    <main id="main-content" role="main" className="flex-1 p-4 md:p-6 max-w-7xl mx-auto w-full">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center mb-6 gap-4">
        <div>
          <h1 className="text-3xl font-display font-bold text-white">{t('staff_portal')}</h1>
          <p className="text-gray-400">Operations & Management Dashboard</p>
        </div>
        <select 
          value={selectedStadium} 
          onChange={(e) => setSelectedStadium(e.target.value)}
          disabled={isStadiumsLoading || stadiums.length === 0}
          className="bg-navy-card border border-gold rounded-lg p-2 text-white font-medium"
        >
          {stadiums.map(s => <option key={s.id} value={s.id}>{s.name}</option>)}
        </select>
      </div>
      {stadiumsError ? <p className="mb-4 text-sm text-red-400">{stadiumsError}</p> : null}

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <div className="lg:col-span-8 flex flex-col gap-6">
          <div className="flex bg-navy-card rounded-lg p-1 border border-gray-800">
            <button className={`flex-1 py-2 text-sm font-medium rounded ${activeTab === 'briefing' ? 'bg-navy text-gold shadow' : 'text-gray-400 hover:text-white'}`} onClick={() => setActiveTab('briefing')}>Volunteer Briefing</button>
            <button className={`flex-1 py-2 text-sm font-medium rounded ${activeTab === 'incident' ? 'bg-navy text-gold shadow' : 'text-gray-400 hover:text-white'}`} onClick={() => setActiveTab('incident')}>Incident Manager</button>
            <button className={`flex-1 py-2 text-sm font-medium rounded ${activeTab === 'crowd' ? 'bg-navy text-gold shadow' : 'text-gray-400 hover:text-white'}`} onClick={() => setActiveTab('crowd')}>Crowd Monitor</button>
          </div>
          
          <div className="flex-1">
            {activeTab === 'briefing' && <VolunteerBriefing />}
            {activeTab === 'incident' && <IncidentReporter />}
            {activeTab === 'crowd' && <div className="h-[500px]"><CrowdHeatmap /></div>}
          </div>
        </div>
        
        <div className="lg:col-span-4 h-[600px]">
          <ChatAssistant />
        </div>
      </div>
    </main>
  );
}
