import React, { useState } from 'react';
import { useApp } from '../context/AppContext';
import { apiUrl } from '../utils/api';

export default function TransportAdvisor() {
  const { selectedStadium, t } = useApp();
  const [location, setLocation] = useState('');
  const [time, setTime] = useState('');
  const [ada, setAda] = useState(false);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!location || !time || !selectedStadium) return;
    setLoading(true);
    setError('');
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
      if (!res.ok) {
        throw new Error(`Transport API failed (HTTP ${res.status})`);
      }
      const data = await res.json();
      setResult(data);
    } catch (err) {
      console.error(err);
      setResult(null);
      setError('Unable to fetch transport advice right now. Please try again.');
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
      {error ? <p className="mt-4 text-sm text-red-400">{error}</p> : null}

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
