import os

base_dir = r"d:\Downloads\google_promptwars_04"

files = {
    "frontend/src/components/CrowdHeatmap.jsx": '''import React, { useState, useEffect } from 'react';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts';
import { apiUrl } from '../utils/api';
import { useApp } from '../context/AppContext';

function CrowdHeatmapComponent() {
  const { selectedStadium, t } = useApp();
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!selectedStadium) return;
    setLoading(true);
    fetch(apiUrl(`/crowd/${selectedStadium}`))
      .then(res => res.json())
      .then(d => {
        setData(d);
        setLoading(false);
      })
      .catch(err => {
        console.error(err);
        setLoading(false);
        // Fallback demo data
        setData({
          zones: {
            A: { density: 0.4, status: 'low' },
            B: { density: 0.86, status: 'critical' },
            C: { density: 0.6, status: 'medium' }
          },
          overall_density: 0.62,
          hotspots: ['B'],
          recommended_gates: ['Gate 1']
        });
      });
  }, [selectedStadium]);

  if (loading) return <div className="h-64 flex items-center justify-center text-gold">{t('loading')}</div>;
  if (!data) return <div className="h-64 flex items-center justify-center text-red-400">Error loading data.</div>;

  const chartData = Object.entries(data.zones).map(([zone, info]) => ({
    name: `Zone ${zone}`,
    density: info.density * 100,
    status: info.status
  }));

  const getColor = (density) => {
    if (density < 50) return '#10b981';
    if (density < 70) return '#f59e0b';
    if (density < 85) return '#f97316';
    return '#ef4444';
  };

  return (
    <div className="bg-navy-card p-4 rounded-xl border border-gray-800 h-full flex flex-col">
      <h3 className="font-display font-bold text-lg text-white mb-4">{t('crowd_density')}</h3>
      <div className="flex gap-4 mb-4">
        <div className="bg-gray-900 p-3 rounded text-center flex-1">
          <div className="text-sm text-gray-400">Overall</div>
          <div className="text-xl font-bold text-white">{(data.overall_density * 100).toFixed(0)}%</div>
        </div>
        <div className="bg-gray-900 p-3 rounded text-center flex-1">
          <div className="text-sm text-gray-400">Hotspots</div>
          <div className="text-xl font-bold text-red-400">{data.hotspots.join(', ') || 'None'}</div>
        </div>
        <div className="bg-gray-900 p-3 rounded text-center flex-1">
          <div className="text-sm text-gray-400">Use Gate</div>
          <div className="text-xl font-bold text-green-400">{data.recommended_gates[0] || 'Any'}</div>
        </div>
      </div>
      <div className="flex-1 min-h-[200px]">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={chartData} margin={{ top: 10, right: 10, left: -20, bottom: 0 }} aria-label="Crowd density chart by zone">
            <XAxis dataKey="name" stroke="#6b7280" fontSize={12} tickLine={false} axisLine={false} />
            <YAxis stroke="#6b7280" fontSize={12} tickLine={false} axisLine={false} tickFormatter={(v) => `${v}%`} />
            <Tooltip 
              cursor={{fill: 'rgba(255,255,255,0.05)'}}
              contentStyle={{ backgroundColor: '#1a2035', border: '1px solid #374151', borderRadius: '8px' }}
              itemStyle={{ color: '#fff' }}
            />
            <Bar dataKey="density" radius={[4, 4, 0, 0]}>
              {chartData.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={getColor(entry.density)} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}

export default React.memo(CrowdHeatmapComponent);
''',
    "frontend/src/components/TransportAdvisor.jsx": '''import React, { useState } from 'react';
import { useApp } from '../context/AppContext';
import { apiUrl } from '../utils/api';

export default function TransportAdvisor() {
  const { selectedStadium, stadiums, t } = useApp();
  const [location, setLocation] = useState('');
  const [time, setTime] = useState('');
  const [ada, setAda] = useState(false);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!location || !time || !selectedStadium) return;
    setLoading(true);
    try {
      const res = await fetch(apiUrl('/transport/advice'), {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          stadium_id: selectedStadium,
          user_location: location,
          arrival_time: time,
          accessibility_needed: ada
        })
      });
      const data = await res.json();
      setResult(data);
    } catch (err) {
      console.error(err);
      // Fallback
      setResult({
        mode: "Public Transit",
        estimated_time: "45 mins",
        steps: ["Walk to nearest station", "Take train to stadium", "Follow signs to gate"],
        parking_info: "Stadium lots available $50",
        accessibility_note: ada ? "ADA paths available" : ""
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-navy-card p-6 rounded-xl border border-gray-800">
      <h3 className="font-display font-bold text-xl text-gold mb-4">{t('transport_advisor')}</h3>
      <form onSubmit={handleSubmit} className="space-y-4">
        <fieldset>
          <legend className="sr-only">Transport Details</legend>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm text-gray-400 mb-1" htmlFor="ta-location">Starting Location</label>
              <input 
                id="ta-location"
                type="text" 
                value={location}
                onChange={(e) => setLocation(e.target.value)}
                required
                aria-required="true"
                className="w-full bg-navy border border-gray-700 rounded p-2 text-white focus:border-gold"
                placeholder="e.g. Downtown Hotel"
              />
            </div>
            <div>
              <label className="block text-sm text-gray-400 mb-1" htmlFor="ta-time">Desired Arrival Time</label>
              <input 
                id="ta-time"
                type="time" 
                value={time}
                onChange={(e) => setTime(e.target.value)}
                required
                aria-required="true"
                className="w-full bg-navy border border-gray-700 rounded p-2 text-white focus:border-gold"
              />
            </div>
          </div>
          <div className="flex items-center gap-2 mt-4">
            <input 
              id="ta-ada"
              type="checkbox" 
              checked={ada}
              onChange={(e) => setAda(e.target.checked)}
              className="w-4 h-4 rounded text-gold focus:ring-gold"
            />
            <label htmlFor="ta-ada" className="text-gray-300">I need wheelchair accessible routing</label>
          </div>
        </fieldset>
        <button 
          type="submit" 
          disabled={loading || !location || !time}
          className="w-full bg-gold hover:bg-gold-light text-navy font-bold py-2 px-4 rounded transition-colors disabled:opacity-50"
        >
          {loading ? t('generating') : 'Get Directions'}
        </button>
      </form>

      {result && (
        <div className="mt-6 p-4 bg-gray-900 rounded-lg border border-gray-700">
          <div className="flex items-center gap-4 mb-4">
            <span className="text-3xl" aria-hidden="true">{result.mode.includes('Walking') ? '🚶' : '🚇'}</span>
            <div>
              <div className="font-bold text-white text-lg">{result.mode}</div>
              <div className="text-gold text-sm">{result.estimated_time}</div>
            </div>
          </div>
          <ol className="list-decimal pl-5 space-y-2 text-gray-300 mb-4">
            {result.steps.map((step, idx) => (
              <li key={idx}>{step}</li>
            ))}
          </ol>
          <div className="text-sm bg-navy p-3 rounded">
            <strong>Parking:</strong> {result.parking_info}
          </div>
          {result.accessibility_note && (
            <div className="mt-2 text-sm text-blue-400 flex gap-2 items-center bg-blue-900/20 p-3 rounded">
              <span>♿</span> {result.accessibility_note}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
''',
    "frontend/src/components/AccessibilityPanel.jsx": '''import React, { useState, useEffect } from 'react';
import { useApp } from '../context/AppContext';
import { apiUrl } from '../utils/api';

export default function AccessibilityPanel() {
  const { selectedStadium, t } = useApp();
  const [data, setData] = useState(null);

  useEffect(() => {
    if (!selectedStadium) return;
    // Just fetch all stadiums and find the selected one since we don't have a /stadium/{id} endpoint
    fetch(apiUrl('/chat/stadiums'))
      .then(res => res.json())
      .then(stadiums => {
        const s = stadiums.find(x => x.id === selectedStadium);
        if(s) setData(s);
      })
      .catch(console.error);
  }, [selectedStadium]);

  if (!data) return null;

  return (
    <div className="bg-navy-card p-6 rounded-xl border border-gray-800 mt-4">
      <h3 className="font-display font-bold text-xl text-white mb-6 border-b border-gray-700 pb-2 flex items-center gap-2">
        <span aria-hidden="true" className="text-blue-400">♿</span> {data.name} Accessibility
      </h3>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <section role="region" aria-label="Entrances" className="space-y-2">
          <h4 className="text-gold font-semibold">Accessible Entrances</h4>
          <p className="text-gray-300 text-lg">Use the following designated ADA gates for smooth entry.</p>
          <ul className="list-disc pl-5 text-gray-300">
            {data.gates?.slice(0, 2).map((g, i) => <li key={i}>{g} ADA</li>) || <li>Main Entrance ADA</li>}
          </ul>
        </section>
        
        <section role="region" aria-label="Medical" className="space-y-2">
          <h4 className="text-gold font-semibold">Medical Center</h4>
          <p className="text-gray-300 text-lg">First aid and medical assistance is available at Section 101.</p>
        </section>

        <section role="region" aria-label="Sensory" className="space-y-2">
          <h4 className="text-gold font-semibold">Sensory Rooms</h4>
          <p className="text-gray-300 text-lg">Quiet zones and sensory bags are available at Fan Services on the main concourse.</p>
        </section>
        
        <section role="region" aria-label="Companion" className="space-y-2">
          <h4 className="text-gold font-semibold">Companion Seating</h4>
          <p className="text-gray-300 text-lg">Available in all zones. Please contact Fan Services for re-accommodation.</p>
        </section>
      </div>
    </div>
  );
}
''',
    "frontend/src/components/VolunteerBriefing.jsx": '''import React, { useState } from 'react';
import { useApp } from '../context/AppContext';
import { apiUrl } from '../utils/api';

const ROLES = ["Gate Marshal","Fan Services","Accessibility Assistant","Medical Support","Transport Coordinator","Media Liaison","Security Support","Food & Beverage"];

function VolunteerBriefingComponent() {
  const { selectedStadium, language, t } = useApp();
  const [role, setRole] = useState(ROLES[0]);
  const [shiftTime, setShiftTime] = useState('');
  const [briefing, setBriefing] = useState('');
  const [loading, setLoading] = useState(false);

  const handleGenerate = async (e) => {
    e.preventDefault();
    if(!shiftTime || !selectedStadium) return;
    setLoading(true);
    setBriefing('');
    try {
      const res = await fetch(apiUrl('/volunteer/briefing'), {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ role, stadium_id: selectedStadium, shift_time: shiftTime, language })
      });
      const data = await res.json();
      setBriefing(data.briefing);
    } catch (err) {
      setBriefing("## Error\\nUnable to generate briefing. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-navy-card p-6 rounded-xl border border-gray-800">
      <h3 className="font-display font-bold text-xl text-gold mb-4">{t('volunteer_briefing')}</h3>
      <form onSubmit={handleGenerate} className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
        <div>
          <label className="block text-sm text-gray-400 mb-1">Role</label>
          <select value={role} onChange={e=>setRole(e.target.value)} className="w-full bg-navy border border-gray-700 rounded p-2 text-white">
            {ROLES.map(r => <option key={r} value={r}>{r}</option>)}
          </select>
        </div>
        <div>
          <label className="block text-sm text-gray-400 mb-1">Shift Time</label>
          <input type="time" required value={shiftTime} onChange={e=>setShiftTime(e.target.value)} className="w-full bg-navy border border-gray-700 rounded p-2 text-white" />
        </div>
        <div className="flex items-end">
          <button type="submit" disabled={loading} className="w-full bg-gold hover:bg-gold-light text-navy font-bold py-2 px-4 rounded disabled:opacity-50">
            {loading ? t('generating') : 'Generate'}
          </button>
        </div>
      </form>

      <div aria-live="polite">
        {loading && <p className="text-gray-400">Generating your briefing...</p>}
        {briefing && (
          <div className="bg-gray-900 border border-gray-700 rounded-lg p-4 relative">
            <button 
              onClick={() => navigator.clipboard.writeText(briefing)}
              className="absolute top-4 right-4 bg-navy border border-gray-600 px-3 py-1 rounded text-sm hover:bg-gray-800"
            >
              {t('copy')}
            </button>
            <div className="prose prose-invert max-w-none whitespace-pre-wrap">
              {briefing}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default React.memo(VolunteerBriefingComponent);
''',
    "frontend/src/components/IncidentReporter.jsx": '''import React, { useState, useEffect } from 'react';
import { useApp } from '../context/AppContext';
import { apiUrl } from '../utils/api';

function IncidentReporterComponent() {
  const { selectedStadium, t } = useApp();
  const [tab, setTab] = useState('report'); // report | active
  const [type, setType] = useState('Medical');
  const [location, setLocation] = useState('');
  const [severity, setSeverity] = useState('medium');
  const [desc, setDesc] = useState('');
  const [responseHtml, setResponseHtml] = useState('');
  const [incidents, setIncidents] = useState([]);

  const fetchActive = () => {
    fetch(apiUrl('/incident/active'))
      .then(res => res.json())
      .then(setIncidents)
      .catch(console.error);
  };

  useEffect(() => {
    if (tab === 'active') {
      fetchActive();
      const int = setInterval(fetchActive, 30000);
      return () => clearInterval(int);
    }
  }, [tab]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if(!location || !desc || !selectedStadium) return;
    try {
      const res = await fetch(apiUrl('/incident/report'), {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ incident_type: type, location, severity, description: desc, stadium_id: selectedStadium })
      });
      const data = await res.json();
      setResponseHtml(data.ai_response);
      setLocation('');
      setDesc('');
    } catch(err) {
      console.error(err);
    }
  };

  const resolve = async (id) => {
    try {
      await fetch(apiUrl(`/incident/resolve/${id}`), { method: 'POST' });
      fetchActive();
    } catch(err) { console.error(err); }
  };

  return (
    <div className="bg-navy-card rounded-xl border border-gray-800 overflow-hidden">
      <div className="flex border-b border-gray-800 bg-navy">
        <button className={`flex-1 p-3 text-center font-medium transition-colors ${tab === 'report' ? 'text-gold border-b-2 border-gold bg-gray-900/50' : 'text-gray-400 hover:text-white'}`} onClick={() => setTab('report')}>
          {t('report_incident')}
        </button>
        <button className={`flex-1 p-3 text-center font-medium transition-colors ${tab === 'active' ? 'text-gold border-b-2 border-gold bg-gray-900/50' : 'text-gray-400 hover:text-white'}`} onClick={() => setTab('active')}>
          {t('active_incidents')}
        </button>
      </div>

      <div className="p-6">
        {tab === 'report' && (
          <div>
            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm text-gray-400 mb-1">Type</label>
                  <select value={type} onChange={e=>setType(e.target.value)} className="w-full bg-navy border border-gray-700 rounded p-2 text-white">
                    <option>Medical</option><option>Security</option><option>Facilities</option><option>Crowd</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm text-gray-400 mb-1">Severity</label>
                  <select value={severity} onChange={e=>setSeverity(e.target.value)} className="w-full bg-navy border border-gray-700 rounded p-2 text-white">
                    <option value="low">Low</option>
                    <option value="medium">Medium</option>
                    <option value="high">High</option>
                    <option value="critical">Critical</option>
                  </select>
                </div>
              </div>
              <div>
                <label className="block text-sm text-gray-400 mb-1">{t('location')}</label>
                <input type="text" required value={location} onChange={e=>setLocation(e.target.value)} className="w-full bg-navy border border-gray-700 rounded p-2 text-white" />
              </div>
              <div>
                <label className="block text-sm text-gray-400 mb-1">{t('description')}</label>
                <textarea required rows="3" value={desc} onChange={e=>setDesc(e.target.value)} className="w-full bg-navy border border-gray-700 rounded p-2 text-white"></textarea>
              </div>
              <button type="submit" className="w-full bg-red-600 hover:bg-red-700 text-white font-bold py-2 px-4 rounded transition-colors">
                {t('submit')}
              </button>
            </form>
            {responseHtml && (
              <div className="mt-6 p-4 bg-gray-900 border-l-4 border-gold rounded">
                <h4 className="font-bold mb-2">AI Response Protocol:</h4>
                <div className="whitespace-pre-wrap text-sm text-gray-300">{responseHtml}</div>
              </div>
            )}
          </div>
        )}

        {tab === 'active' && (
          <div className="space-y-3">
            {incidents.length === 0 ? <p className="text-gray-400 italic">No active incidents.</p> : null}
            {incidents.map(inc => (
              <div key={inc.id} className="bg-gray-900 border border-gray-700 rounded p-4 flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
                <div>
                  <div className="flex items-center gap-2 mb-1">
                    <span className={`px-2 py-0.5 rounded text-xs font-bold uppercase ${inc.severity==='critical'?'bg-red-900 text-red-200':inc.severity==='high'?'bg-orange-900 text-orange-200':'bg-yellow-900 text-yellow-200'}`}>
                      {inc.severity}
                    </span>
                    <span className="font-bold text-white">{inc.type}</span>
                    <span className="text-gray-400 text-sm">@ {inc.location} ({inc.stadium_name})</span>
                  </div>
                  <p className="text-sm text-gray-300">{inc.description}</p>
                </div>
                <button onClick={() => resolve(inc.id)} className="bg-navy hover:bg-gray-800 border border-gray-600 px-3 py-1 rounded text-sm whitespace-nowrap">
                  {t('resolve')}
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default React.memo(IncidentReporterComponent);
''',
    "frontend/src/pages/Home.jsx": '''import React from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { useApp } from '../context/AppContext';

export default function Home() {
  const { t, setUserRole } = useApp();

  const handleRole = (role) => setUserRole(role);

  return (
    <main id="main-content" role="main" className="flex-1 bg-gradient-to-br from-navy via-navy to-navy-light relative overflow-hidden">
      {/* Decorative bg elements */}
      <div className="absolute top-0 right-0 w-96 h-96 bg-gold/5 rounded-full blur-3xl -translate-y-1/2 translate-x-1/2"></div>
      
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <div className="text-center mb-16">
          <motion.h1 
            initial={{ y: -20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            className="text-5xl md:text-7xl font-display font-extrabold text-white tracking-tight mb-6"
          >
            Stadium<span className="text-gold">IQ</span>
          </motion.h1>
          <motion.p 
            initial={{ y: 20, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.1 }}
            className="text-xl md:text-2xl text-gray-300 max-w-3xl mx-auto"
          >
            AI-powered assistant for FIFA World Cup 2026 fans, volunteers and staff.
          </motion.p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-5xl mx-auto mb-20">
          <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.2 }}>
            <Link to="/fan" onClick={() => handleRole('fan')} className="block bg-navy-card hover:bg-gray-800 border border-gray-700 p-8 rounded-2xl text-center transition-all hover:scale-105 hover:border-gold group">
              <div className="text-6xl mb-4 group-hover:animate-bounce">🎫</div>
              <h2 className="text-2xl font-bold text-white mb-2">{t('fan_assistant')}</h2>
              <p className="text-gray-400">Navigate stadiums, find food, and get transport advice.</p>
            </Link>
          </motion.div>
          
          <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.3 }}>
            <Link to="/staff" onClick={() => handleRole('volunteer')} className="block bg-navy-card hover:bg-gray-800 border border-gray-700 p-8 rounded-2xl text-center transition-all hover:scale-105 hover:border-gold group">
              <div className="text-6xl mb-4 group-hover:animate-bounce">🙋</div>
              <h2 className="text-2xl font-bold text-white mb-2">Volunteer Portal</h2>
              <p className="text-gray-400">Get AI-generated role briefings and operational guidance.</p>
            </Link>
          </motion.div>

          <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.4 }}>
            <Link to="/staff" onClick={() => handleRole('staff')} className="block bg-navy-card hover:bg-gray-800 border border-gray-700 p-8 rounded-2xl text-center transition-all hover:scale-105 hover:border-gold group">
              <div className="text-6xl mb-4 group-hover:animate-bounce">🛡️</div>
              <h2 className="text-2xl font-bold text-white mb-2">Staff Ops</h2>
              <p className="text-gray-400">Monitor crowd density and resolve incidents in real-time.</p>
            </Link>
          </motion.div>
        </div>

        <motion.div 
          initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.5 }}
          className="grid grid-cols-2 md:grid-cols-4 gap-4 text-center max-w-4xl mx-auto bg-navy-card/50 p-6 rounded-xl border border-gray-800"
        >
          <div><div className="text-3xl font-display font-bold text-gold">16</div><div className="text-sm text-gray-400">Stadiums</div></div>
          <div><div className="text-3xl font-display font-bold text-gold">48</div><div className="text-sm text-gray-400">Matches</div></div>
          <div><div className="text-3xl font-display font-bold text-gold">32</div><div className="text-sm text-gray-400">Teams</div></div>
          <div><div className="text-3xl font-display font-bold text-gold">5</div><div className="text-sm text-gray-400">Languages</div></div>
        </motion.div>
      </div>
    </main>
  );
}
''',
    "frontend/src/pages/FanAssistant.jsx": '''import React, { useState } from 'react';
import { useApp } from '../context/AppContext';
import ChatAssistant from '../components/ChatAssistant';
import StadiumMap from '../components/StadiumMap';
import CrowdHeatmap from '../components/CrowdHeatmap';
import TransportAdvisor from '../components/TransportAdvisor';
import AccessibilityPanel from '../components/AccessibilityPanel';

export default function FanAssistant() {
  const { stadiums, selectedStadium, setSelectedStadium, t } = useApp();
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
            className="bg-navy-card border border-gold rounded-lg p-2 text-white font-medium focus:outline-none"
            aria-label="Select Stadium"
          >
            <option value="" disabled>{t('stadium_select')}</option>
            {stadiums.map(s => <option key={s.id} value={s.id}>{s.name} ({s.city})</option>)}
          </select>
        </div>
      </div>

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
''',
    "frontend/src/pages/StaffPortal.jsx": '''import React, { useState } from 'react';
import { useApp } from '../context/AppContext';
import VolunteerBriefing from '../components/VolunteerBriefing';
import IncidentReporter from '../components/IncidentReporter';
import CrowdHeatmap from '../components/CrowdHeatmap';
import ChatAssistant from '../components/ChatAssistant';

export default function StaffPortal() {
  const { stadiums, selectedStadium, setSelectedStadium, userRole, t } = useApp();
  const [activeTab, setActiveTab] = useState(userRole === 'volunteer' ? 'briefing' : 'incident');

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
          className="bg-navy-card border border-gold rounded-lg p-2 text-white font-medium"
        >
          {stadiums.map(s => <option key={s.id} value={s.id}>{s.name}</option>)}
        </select>
      </div>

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
''',
    "frontend/src/pages/AccessibilityPage.jsx": '''import React, { useState } from 'react';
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
''',
    "frontend/tests/stadiumiq.spec.js": '''import { test, expect } from '@playwright/test';

test.describe('Core', () => {
  test('homepage loads successfully', async ({ page }) => {
    await page.goto('/');
    await expect(page).toHaveURL('/');
  });

  test('title contains StadiumIQ', async ({ page }) => {
    await page.goto('/');
    await expect(page).toHaveTitle(/StadiumIQ/);
  });

  test('h1 visible on homepage', async ({ page }) => {
    await page.goto('/');
    const h1 = page.locator('h1');
    await expect(h1).toBeVisible();
    await expect(h1).toContainText('Stadium');
  });

  test('meta description exists', async ({ page }) => {
    await page.goto('/');
    const meta = page.locator('meta[name="description"]');
    await expect(meta).toHaveAttribute('content', /StadiumIQ/);
  });

  test('favicon link exists', async ({ page }) => {
    await page.goto('/');
    const favicon = page.locator('link[rel="icon"]');
    await expect(favicon).toHaveAttribute('href', '/favicon.svg');
  });
});

test.describe('Navigation', () => {
  test('nav has aria-label', async ({ page }) => {
    await page.goto('/');
    const nav = page.locator('nav[aria-label="Main navigation"]');
    await expect(nav).toBeVisible();
  });

  test('skip to content link in DOM', async ({ page }) => {
    await page.goto('/');
    const skipLink = page.locator('a[href="#main-content"]');
    await expect(skipLink).toBeAttached();
  });

  test('all 4 nav links present', async ({ page }) => {
    await page.goto('/');
    const nav = page.locator('nav');
    await expect(nav.locator('a[href="/"]')).toBeAttached();
    await expect(nav.locator('a[href="/fan"]')).toBeAttached();
    await expect(nav.locator('a[href="/staff"]')).toBeAttached();
    await expect(nav.locator('a[href="/accessibility"]')).toBeAttached();
  });

  test('CTA buttons visible on home', async ({ page }) => {
    await page.goto('/');
    const main = page.locator('main');
    await expect(main.locator('a[href="/fan"]')).toBeVisible();
    await expect(main.locator('a[href="/staff"]').first()).toBeVisible();
  });
});

test.describe('Accessibility', () => {
  test('html lang=en', async ({ page }) => {
    await page.goto('/');
    const html = page.locator('html');
    await expect(html).toHaveAttribute('lang', 'en');
  });

  test('viewport meta exists', async ({ page }) => {
    await page.goto('/');
    const meta = page.locator('meta[name="viewport"]');
    await expect(meta).toBeAttached();
  });

  test('OG meta title exists', async ({ page }) => {
    await page.goto('/');
    const meta = page.locator('meta[property="og:title"]');
    await expect(meta).toBeAttached();
  });

  test('SVG elements present', async ({ page }) => {
    await page.goto('/fan');
    // Wait for the Stadium Map tab to be active and SVG to render
    await page.waitForTimeout(1000);
    const svg = page.locator('svg[role="img"]').first();
    await expect(svg).toBeAttached();
  });
});

test.describe('Pages', () => {
  test('/fan loads', async ({ page }) => {
    await page.goto('/fan');
    const h1 = page.locator('h1');
    await expect(h1).toContainText('Fan Assistant');
  });

  test('/staff loads', async ({ page }) => {
    await page.goto('/staff');
    const h1 = page.locator('h1');
    await expect(h1).toContainText('Staff Portal');
  });

  test('/accessibility loads', async ({ page }) => {
    await page.goto('/accessibility');
    const h1 = page.locator('h1');
    await expect(h1).toContainText('Accessibility');
  });

  test('dashboard handles route correctly', async ({ page }) => {
    await page.goto('/');
    await page.click('nav a[href="/fan"]');
    await expect(page).toHaveURL(/.*\/fan/);
  });
});

test.describe('Performance', () => {
  test('homepage loads under 5s', async ({ page }) => {
    const start = Date.now();
    await page.goto('/');
    await page.waitForSelector('h1');
    const end = Date.now();
    expect(end - start).toBeLessThan(5000);
  });

  test('/fan loads under 5s', async ({ page }) => {
    const start = Date.now();
    await page.goto('/fan');
    await page.waitForSelector('h1');
    const end = Date.now();
    expect(end - start).toBeLessThan(5000);
  });

  test('no console errors on load', async ({ page }) => {
    const errors = [];
    page.on('console', msg => {
      if (msg.type() === 'error') {
        // ignore 404s for API since backend might not be running in test
        if (!msg.text().includes('Failed to load resource')) {
          errors.push(msg.text());
        }
      }
    });
    await page.goto('/');
    expect(errors.length).toBe(0);
  });
});
'''
}

for path, content in files.items():
    full_path = os.path.join(base_dir, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("React app setup phase 2 generated successfully!")
