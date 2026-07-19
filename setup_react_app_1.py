import os

base_dir = r"d:\Downloads\google_promptwars_04"

files = {
    "frontend/src/main.jsx": '''import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
''',
    "frontend/src/index.css": '''@tailwind base;
@tailwind components;
@tailwind utilities;

body {
  background-color: #0a0e1a;
  color: #ffffff;
  font-family: 'Inter', sans-serif;
}

.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0,0,0,0);
  white-space: nowrap;
  border-width: 0;
}

.sr-only:focus {
  position: static;
  width: auto;
  height: auto;
  padding: inherit;
  margin: inherit;
  overflow: visible;
  clip: auto;
  white-space: normal;
}
''',
    "frontend/src/App.jsx": '''import React, { Suspense } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { AnimatePresence } from 'framer-motion';
import { AppProvider } from './context/AppContext';
import ErrorBoundary from './components/ErrorBoundary';
import Navbar from './components/Navbar';

const Home = React.lazy(() => import('./pages/Home'));
const FanAssistant = React.lazy(() => import('./pages/FanAssistant'));
const StaffPortal = React.lazy(() => import('./pages/StaffPortal'));
const AccessibilityPage = React.lazy(() => import('./pages/AccessibilityPage'));

const PageLoader = () => (
  <div className="flex h-screen items-center justify-center bg-navy">
    <div className="h-16 w-16 animate-spin rounded-full border-4 border-navy-card border-t-gold"></div>
  </div>
);

function App() {
  return (
    <ErrorBoundary>
      <AppProvider>
        <Router>
          <div className="min-h-screen bg-navy text-white flex flex-col">
            <Navbar />
            <Suspense fallback={<PageLoader />}>
              <AnimatePresence mode="wait">
                <Routes>
                  <Route path="/" element={<Home />} />
                  <Route path="/fan" element={<FanAssistant />} />
                  <Route path="/staff" element={<StaffPortal />} />
                  <Route path="/accessibility" element={<AccessibilityPage />} />
                </Routes>
              </AnimatePresence>
            </Suspense>
          </div>
        </Router>
      </AppProvider>
    </ErrorBoundary>
  );
}

export default App;
''',
    "frontend/src/context/AppContext.jsx": '''import React, { createContext, useContext, useState, useEffect } from 'react';
import { apiUrl } from '../utils/api';
import { t } from '../utils/i18n';

const AppContext = createContext();

export const AppProvider = ({ children }) => {
  const [language, setLanguage] = useState('en');
  const [userRole, setUserRole] = useState('fan'); // fan, volunteer, staff
  const [selectedStadium, setSelectedStadium] = useState('');
  const [stadiums, setStadiums] = useState([
    { id: 's1', name: 'MetLife Stadium', city: 'New York/NJ', capacity: 82500 },
    { id: 's2', name: 'AT&T Stadium', city: 'Dallas', capacity: 80000 },
    { id: 's3', name: 'SoFi Stadium', city: 'Los Angeles', capacity: 70240 }
  ]);

  useEffect(() => {
    fetch(apiUrl('/chat/stadiums'))
      .then(res => res.json())
      .then(data => {
        if (data && data.length > 0) {
          setStadiums(data);
          if (!selectedStadium) setSelectedStadium(data[0].id);
        }
      })
      .catch(err => console.error("Failed to load stadiums:", err));
  }, []);

  const translate = (key) => t(language, key);

  const value = {
    language,
    setLanguage,
    userRole,
    setUserRole,
    selectedStadium,
    setSelectedStadium,
    stadiums,
    t: translate
  };

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
};

export const useApp = () => useContext(AppContext);
''',
    "frontend/src/components/ErrorBoundary.jsx": '''import React from 'react';

class ErrorBoundary extends React.Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError(error) {
    return { hasError: true };
  }

  componentDidCatch(error, errorInfo) {
    console.error("Uncaught error:", error, errorInfo);
  }

  render() {
    if (this.state.hasError) {
      return (
        <div role="alert" className="min-h-screen bg-navy flex flex-col items-center justify-center text-white p-4">
          <div className="bg-navy-card border border-gold p-8 rounded-xl max-w-md w-full text-center shadow-lg shadow-gold/20">
            <h2 className="text-2xl font-display font-bold text-gold mb-4">Something went wrong</h2>
            <p className="mb-6 text-gray-300">We encountered an unexpected error.</p>
            <button 
              onClick={() => window.location.reload()} 
              aria-label="Reload page"
              className="bg-gold text-navy font-bold py-2 px-6 rounded hover:bg-gold-light transition-colors"
            >
              Reload Page
            </button>
          </div>
        </div>
      );
    }
    return this.props.children;
  }
}

export default ErrorBoundary;
''',
    "frontend/src/components/LanguageSelector.jsx": '''import React from 'react';
import { useApp } from '../context/AppContext';

const LANGUAGES = [
  { code: 'en', label: '🇺🇸 English' },
  { code: 'es', label: '🇪🇸 Español' },
  { code: 'fr', label: '🇫🇷 Français' },
  { code: 'ar', label: '🇸🇦 العربية' },
  { code: 'pt', label: '🇧🇷 Português' }
];

export default function LanguageSelector() {
  const { language, setLanguage } = useApp();
  
  return (
    <select 
      value={language}
      onChange={(e) => setLanguage(e.target.value)}
      aria-label="Select language"
      className="bg-navy-card text-white border border-gray-600 rounded px-2 py-1 focus:outline-none focus:border-gold cursor-pointer"
    >
      {LANGUAGES.map(lang => (
        <option key={lang.code} value={lang.code}>{lang.label}</option>
      ))}
    </select>
  );
}
''',
    "frontend/src/components/Navbar.jsx": '''import React, { useState } from 'react';
import { NavLink, Link } from 'react-router-dom';
import { FiMenu, FiX } from 'react-icons/fi';
import { useApp } from '../context/AppContext';
import LanguageSelector from './LanguageSelector';

export default function Navbar() {
  const [isOpen, setIsOpen] = useState(false);
  const { userRole, setUserRole, t } = useApp();

  const navLinks = [
    { path: '/', label: 'home' },
    { path: '/fan', label: 'fan_assistant' },
    { path: '/staff', label: 'staff_portal' },
    { path: '/accessibility', label: 'accessibility' }
  ];

  return (
    <nav className="sticky top-0 z-50 bg-navy/80 backdrop-blur-md border-b border-gray-800" aria-label="Main navigation">
      <a href="#main-content" className="sr-only focus:not-sr-only focus:p-4 focus:bg-gold focus:text-navy absolute">
        Skip to main content
      </a>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          <div className="flex-shrink-0">
            <Link to="/" className="flex items-center gap-2">
              <span className="text-2xl" aria-hidden="true">⚽</span>
              <span className="font-display font-bold text-xl tracking-wider text-gold">StadiumIQ</span>
            </Link>
          </div>
          
          <div className="hidden md:flex items-center space-x-6">
            {navLinks.map(link => (
              <NavLink 
                key={link.path} 
                to={link.path}
                className={({ isActive }) => `font-medium hover:text-gold transition-colors ${isActive ? 'text-gold' : 'text-gray-300'}`}
                aria-current={({ isActive }) => isActive ? 'page' : undefined}
              >
                {t(link.label)}
              </NavLink>
            ))}
            <div className="flex items-center gap-2 ml-4 pl-4 border-l border-gray-700">
              <select 
                value={userRole} 
                onChange={(e) => setUserRole(e.target.value)}
                aria-label="Your Role"
                className="bg-navy-card border border-gray-600 rounded px-2 py-1 text-sm focus:outline-none focus:border-gold"
              >
                <option value="fan">{t('fan')}</option>
                <option value="volunteer">{t('volunteer')}</option>
                <option value="staff">{t('staff')}</option>
              </select>
              <LanguageSelector />
            </div>
          </div>
          
          <div className="md:hidden flex items-center">
            <button onClick={() => setIsOpen(!isOpen)} aria-label="Toggle menu" className="text-gray-300 hover:text-white p-2">
              {isOpen ? <FiX size={24} /> : <FiMenu size={24} />}
            </button>
          </div>
        </div>
      </div>
      
      {isOpen && (
        <div className="md:hidden bg-navy-card border-b border-gray-800 px-2 pt-2 pb-3 space-y-1">
          {navLinks.map(link => (
            <NavLink 
              key={link.path} 
              to={link.path}
              onClick={() => setIsOpen(false)}
              className={({ isActive }) => `block px-3 py-2 rounded-md font-medium ${isActive ? 'bg-navy text-gold' : 'text-gray-300 hover:bg-navy hover:text-white'}`}
            >
              {t(link.label)}
            </NavLink>
          ))}
          <div className="px-3 py-2 flex flex-col gap-3">
            <label className="text-sm text-gray-400">{t('your_role')}</label>
            <select 
              value={userRole} 
              onChange={(e) => setUserRole(e.target.value)}
              aria-label="Your Role"
              className="bg-navy border border-gray-600 rounded p-2 focus:border-gold"
            >
              <option value="fan">{t('fan')}</option>
              <option value="volunteer">{t('volunteer')}</option>
              <option value="staff">{t('staff')}</option>
            </select>
            <LanguageSelector />
          </div>
        </div>
      )}
    </nav>
  );
}
''',
    "frontend/src/components/StadiumMap.jsx": '''import React from 'react';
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
''',
    "frontend/src/components/ChatAssistant.jsx": '''import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { FiSend } from 'react-icons/fi';
import { useApp } from '../context/AppContext';
import { apiUrl } from '../utils/api';

export default function ChatAssistant() {
  const { language, userRole, selectedStadium, t } = useApp();
  const [messages, setMessages] = useState([{ role: 'assistant', content: t('welcome') }]);
  const [input, setInput] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const [suggestions, setSuggestions] = useState([]);
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isTyping]);

  useEffect(() => {
    const defaultSugs = {
      fan: ["Where is my seat?", "What food is available?", "How do I reach the stadium?"],
      volunteer: ["What are my duties today?", "Where is the briefing room?", "Emergency procedures?"],
      staff: ["Current crowd levels?", "Any active incidents?", "Transport status update?"]
    };
    setSuggestions(defaultSugs[userRole] || []);
  }, [userRole]);

  const sendMessage = async (text) => {
    if (!text.trim()) return;
    const newMsg = { role: 'user', content: text };
    const newHistory = [...messages, newMsg].slice(-50);
    setMessages(newHistory);
    setInput('');
    setIsTyping(true);

    try {
      const res = await fetch(apiUrl('/chat/message'), {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: text,
          language,
          stadium_id: selectedStadium,
          user_role: userRole,
          conversation_history: messages.slice(-10)
        })
      });
      if (!res.ok) throw new Error('API Error');
      const data = await res.json();
      setMessages([...newHistory, { role: 'assistant', content: data.reply }]);
      if (data.suggestions?.length) setSuggestions(data.suggestions);
    } catch (err) {
      console.error(err);
      setMessages([...newHistory, { role: 'assistant', content: 'Connection error. ' + t('error_retry') }]);
    } finally {
      setIsTyping(false);
    }
  };

  return (
    <div className="flex flex-col h-[600px] max-h-[80vh] bg-navy-card rounded-xl border border-gray-800 overflow-hidden shadow-xl">
      <div className="bg-navy p-4 border-b border-gray-800 flex justify-between items-center">
        <h2 className="font-display font-bold text-lg text-gold flex items-center gap-2">
          <span>⚽</span> StadiumIQ Assistant
        </h2>
        <span className="text-xs bg-gray-800 px-2 py-1 rounded text-gray-300 capitalize">{userRole}</span>
      </div>
      
      <div className="flex-1 overflow-y-auto p-4 space-y-4" aria-live="polite">
        <AnimatePresence initial={false}>
          {messages.map((msg, i) => (
            <motion.div 
              key={i}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div className={`max-w-[85%] rounded-2xl p-3 ${msg.role === 'user' ? 'bg-gold text-navy rounded-tr-sm' : 'bg-gray-800 text-white rounded-tl-sm'}`}>
                {msg.content}
              </div>
            </motion.div>
          ))}
          {isTyping && (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="flex justify-start">
              <div className="bg-gray-800 rounded-2xl p-4 rounded-tl-sm flex gap-1 items-center h-10">
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
              </div>
            </motion.div>
          )}
        </AnimatePresence>
        <div ref={bottomRef} />
      </div>

      <div className="p-3 bg-navy border-t border-gray-800">
        <div className="flex gap-2 overflow-x-auto pb-2 scrollbar-hide">
          {suggestions.map((sug, i) => (
            <button 
              key={i} 
              onClick={() => sendMessage(sug)}
              className="whitespace-nowrap text-xs bg-gray-800 hover:bg-gray-700 text-gray-300 px-3 py-1.5 rounded-full border border-gray-700 transition-colors"
            >
              {sug}
            </button>
          ))}
        </div>
        <form 
          onSubmit={(e) => { e.preventDefault(); sendMessage(input); }}
          className="flex gap-2"
        >
          <input 
            type="text" 
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder={t('chat_placeholder')}
            aria-label="Chat input"
            className="flex-1 bg-gray-900 border border-gray-700 rounded-lg px-4 py-2 focus:outline-none focus:border-gold focus:ring-1 focus:ring-gold text-white"
          />
          <button 
            type="submit" 
            disabled={!input.trim() || isTyping}
            aria-label={t('send')}
            className="bg-gold hover:bg-gold-light text-navy p-3 rounded-lg disabled:opacity-50 transition-colors flex items-center justify-center"
          >
            <FiSend />
          </button>
        </form>
      </div>
    </div>
  );
}
'''
}

for path, content in files.items():
    full_path = os.path.join(base_dir, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("React app setup phase 1 generated successfully!")
