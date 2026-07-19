import React, { useState, useEffect } from 'react';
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
  const [error, setError] = useState('');

  const fetchActive = () => {
    setError('');
    fetch(apiUrl('/incident/active'))
      .then((res) => {
        if (!res.ok) {
          throw new Error(`Failed to fetch incidents (HTTP ${res.status})`);
        }
        return res.json();
      })
      .then(setIncidents)
      .catch((err) => {
        console.error(err);
        setError('Unable to load active incidents right now.');
      });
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
    if(!location || !desc || !selectedStadium) {
      setError('Please fill all required incident fields.');
      return;
    }
    setError('');
    try {
      const res = await fetch(apiUrl('/incident/report'), {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ incident_type: type, location, severity, description: desc, stadium_id: selectedStadium })
      });
      if (!res.ok) {
        throw new Error(`Failed to report incident (HTTP ${res.status})`);
      }
      const data = await res.json();
      setResponseHtml(data.ai_response);
      setLocation('');
      setDesc('');
    } catch(err) {
      console.error(err);
      setError('Unable to submit incident. Please retry in a moment.');
    }
  };

  const resolve = async (id) => {
    try {
      const res = await fetch(apiUrl(`/incident/resolve/${id}`), { method: 'POST' });
      if (!res.ok) {
        throw new Error(`Unable to resolve incident ${id} (HTTP ${res.status})`);
      }
      fetchActive();
    } catch(err) {
      console.error(err);
      setError('Unable to resolve incident right now.');
    }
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
            {error ? <p className="mt-4 text-sm text-red-400">{error}</p> : null}
          </div>
        )}

        {tab === 'active' && (
          <div className="space-y-3">
            {error ? <p className="text-sm text-red-400">{error}</p> : null}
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
