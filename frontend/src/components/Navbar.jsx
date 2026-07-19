import React, { useState } from 'react';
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
