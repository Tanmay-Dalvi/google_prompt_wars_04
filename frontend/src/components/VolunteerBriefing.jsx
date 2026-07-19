import React, { useState } from 'react';
import { useApp } from '../context/AppContext';
import { apiUrl } from '../utils/api';

const ROLES = ["Gate Marshal","Fan Services","Accessibility Assistant","Medical Support","Transport Coordinator","Media Liaison","Security Support","Food & Beverage"];

function VolunteerBriefingComponent() {
  const { selectedStadium, language, t } = useApp();
  const [role, setRole] = useState(ROLES[0]);
  const [shiftTime, setShiftTime] = useState('');
  const [briefing, setBriefing] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleGenerate = async (e) => {
    e.preventDefault();
    if(!shiftTime || !selectedStadium) return;
    setLoading(true);
    setBriefing('');
    setError('');
    try {
      const res = await fetch(apiUrl('/volunteer/briefing'), {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ role, stadium_id: selectedStadium, shift_time: shiftTime, language })
      });
      if (!res.ok) {
        throw new Error(`Volunteer briefing API failed (HTTP ${res.status})`);
      }
      const data = await res.json();
      setBriefing(data.briefing);
    } catch (err) {
      console.error(err);
      setError('Unable to generate briefing. Please try again.');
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
        {error ? <p className="text-sm text-red-400">{error}</p> : null}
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
