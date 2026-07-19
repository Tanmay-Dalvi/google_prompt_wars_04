import React, { useState, useEffect } from 'react';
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
