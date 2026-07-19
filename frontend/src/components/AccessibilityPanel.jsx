import React from 'react';
import { useApp } from '../context/AppContext';

export default function AccessibilityPanel() {
  const { selectedStadiumDetails: data } = useApp();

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
            {(data.accessibility_entrances?.length ? data.accessibility_entrances : ['Main Entrance ADA']).map((entrance) => (
              <li key={entrance}>{entrance}</li>
            ))}
          </ul>
        </section>
        
        <section role="region" aria-label="Medical" className="space-y-2">
          <h4 className="text-gold font-semibold">Medical Center</h4>
          <p className="text-gray-300 text-lg">First aid and medical assistance is available at {data.medical_center || 'Section 101'}.</p>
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
