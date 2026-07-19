import React from 'react';
import { motion } from 'framer-motion';
import { useApp } from '../context/AppContext';

export default function StadiumMap({ densityData }) {
  const { t } = useApp();
  
  const zones = [
    { id: 'A', path: "M50,150 Q50,50 200,50 L200,100 Q100,100 100,150 Z", label: {x: 100, y: 80} },
    { id: 'B', path: "M200,50 Q350,50 350,150 L300,150 Q300,100 200,100 Z", label: {x: 300, y: 80} },
    { id: 'C', path: "M350,150 Q350,250 200,250 L200,200 Q300,200 300,150 Z", label: {x: 300, y: 220} },
    { id: 'D', path: "M200,250 Q50,250 50,150 L100,150 Q100,200 200,200 Z", label: {x: 100, y: 220} }
  ];

  const getDensityColor = (zoneId) => {
    if (!densityData || !densityData.zones || !densityData.zones[zoneId]) return '#1a2035'; // navy-card
    const d = densityData.zones[zoneId].density;
    if (d < 0.5) return '#10b981'; // green
    if (d < 0.7) return '#f59e0b'; // yellow/gold
    if (d < 0.85) return '#f97316'; // orange
    return '#ef4444'; // red
  };

  return (
    <div className="w-full flex justify-center p-4 bg-navy-card rounded-xl border border-gray-800">
      <svg width="400" height="300" viewBox="0 0 400 300" role="img" aria-label="Stadium Map with zones A to D">
        <title>Stadium Map Visualization</title>
        {/* Pitch */}
        <rect x="120" y="100" width="160" height="100" fill="#065f46" rx="10" />
        <circle cx="200" cy="150" r="20" fill="none" stroke="#fff" strokeWidth="2" opacity="0.5" />
        <line x1="200" y1="100" x2="200" y2="200" stroke="#fff" strokeWidth="2" opacity="0.5" />
        
        {/* Zones */}
        {zones.map(zone => (
          <motion.path 
            key={zone.id}
            d={zone.path}
            fill={getDensityColor(zone.id)}
            stroke="#0a0e1a"
            strokeWidth="3"
            initial={{ opacity: 0 }}
            animate={{ opacity: 0.9 }}
            whileHover={{ opacity: 1, cursor: 'pointer' }}
            transition={{ duration: 0.5 }}
          />
        ))}
        {/* Labels */}
        {zones.map(zone => (
          <text key={`l-${zone.id}`} x={zone.label.x} y={zone.label.y} fill="#fff" fontSize="16" fontWeight="bold" textAnchor="middle">
            {zone.id}
          </text>
        ))}
        {/* ADA Gates */}
        <text x="30" y="160" fill="#3b82f6" fontSize="20" title="Gate 1 ADA">♿</text>
        <text x="360" y="160" fill="#3b82f6" fontSize="20" title="Gate 3 ADA">♿</text>
      </svg>
    </div>
  );
}
