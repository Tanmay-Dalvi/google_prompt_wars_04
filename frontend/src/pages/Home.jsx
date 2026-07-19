import React from 'react';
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
          <div><div className="text-3xl font-display font-bold text-gold">104</div><div className="text-sm text-gray-400">Matches</div></div>
          <div><div className="text-3xl font-display font-bold text-gold">48</div><div className="text-sm text-gray-400">Teams</div></div>
          <div><div className="text-3xl font-display font-bold text-gold">3</div><div className="text-sm text-gray-400">Host Countries</div></div>
        </motion.div>
      </div>
    </main>
  );
}
