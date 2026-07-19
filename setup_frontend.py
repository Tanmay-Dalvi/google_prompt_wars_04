import os

base_dir = r"d:\Downloads\google_promptwars_04"

files = {
    "frontend/.gitignore": "node_modules/\ndist/\n.env\n.env.local\ntest-results/\nplaywright-report/\n",
    "frontend/.env.example": "VITE_API_URL=https://your-backend.onrender.com\n",
    "frontend/.env": "VITE_API_URL=http://localhost:8000\n",
    "frontend/public/favicon.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <circle cx="50" cy="50" r="45" fill="#0a0e1a" stroke="#f59e0b" stroke-width="5"/>
  <text x="50" y="65" text-anchor="middle" font-size="50" fill="#f59e0b">⚽</text>
</svg>''',
    "frontend/tailwind.config.js": '''export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        navy: { DEFAULT: "#0a0e1a", light: "#111827", card: "#1a2035" },
        gold: { DEFAULT: "#f59e0b", light: "#fbbf24", dark: "#d97706" },
      },
      fontFamily: { sans: ["Inter", "sans-serif"], display: ["Orbitron", "sans-serif"] },
    },
  },
  plugins: [],
}''',
    "frontend/vite.config.js": '''import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
export default defineConfig({
  plugins: [react()],
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('node_modules')) {
            if (id.includes('framer-motion')) return 'animation-vendor';
            if (id.includes('recharts')) return 'charts-vendor';
            if (id.includes('react-router')) return 'router-vendor';
            if (id.includes('react-dom') || id.includes('/react/')) return 'react-vendor';
          }
        }
      }
    },
    target: 'esnext', minify: 'esbuild', sourcemap: false, cssMinify: true,
  },
  esbuild: { drop: ['console', 'debugger'], legalComments: 'none' }
})''',
    "frontend/vercel.json": '''{
  "rewrites": [{"source": "/(.*)", "destination": "/index.html"}],
  "headers": [{
    "source": "/(.*)",
    "headers": [
      {"key": "X-Content-Type-Options", "value": "nosniff"},
      {"key": "X-Frame-Options", "value": "SAMEORIGIN"},
      {"key": "X-XSS-Protection", "value": "1; mode=block"},
      {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
      {"key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=(self)"},
      {"key": "Strict-Transport-Security", "value": "max-age=31536000; includeSubDomains"}
    ]
  }]
}''',
    "frontend/package.json": '''{
  "name": "stadiumiq-frontend",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview",
    "test": "playwright test",
    "lint": "eslint ."
  },
  "dependencies": {
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "react-router-dom": "^6.26.2",
    "framer-motion": "^11.3.31",
    "recharts": "^2.12.7",
    "react-icons": "^5.3.0"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.3.1",
    "vite": "^5.4.8",
    "tailwindcss": "^3.4.13",
    "autoprefixer": "^10.4.20",
    "postcss": "^8.4.47",
    "@playwright/test": "^1.47.2",
    "eslint": "^9.11.1",
    "globals": "^15.9.0"
  }
}''',
    "frontend/index.html": '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="StadiumIQ — AI-powered assistant for FIFA World Cup 2026 fans, volunteers and staff. Navigate stadiums, get real-time crowd info, and plan your journey.">
  <meta property="og:title" content="StadiumIQ — FIFA World Cup 2026 AI Assistant">
  <meta property="og:description" content="AI-powered stadium navigation, crowd management, and fan assistance for FIFA WC 2026">
  <meta name="theme-color" content="#f59e0b">
  <meta name="robots" content="index, follow">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Orbitron:wght@600;700;800&display=swap" rel="stylesheet">
  <title>StadiumIQ — FIFA World Cup 2026 AI Assistant</title>
</head>
<body>
  <div id="root"></div>
  <script type="module" src="/src/main.jsx"></script>
</body>
</html>''',
    "frontend/src/utils/api.js": '''/**
 * Centralized API URL helper for StadiumIQ.
 * Uses VITE_API_URL environment variable — never hardcodes localhost.
 */
const API_BASE = import.meta.env.VITE_API_URL || '';
export const apiUrl = (path) => `${API_BASE}${path}`;
export default apiUrl;''',
    "frontend/src/utils/i18n.js": '''/**
 * Internationalization strings for StadiumIQ.
 * Supports: English, Spanish, French, Arabic, Portuguese
 */
export const translations = {
  en: { welcome:"Welcome to StadiumIQ", fan_assistant:"Fan Assistant", staff_portal:"Staff Portal", accessibility:"Accessibility", chat_placeholder:"Ask me anything about the stadium...", send:"Send", stadium_select:"Select Stadium", your_role:"Your Role", fan:"Fan", volunteer:"Volunteer", staff:"Staff", transport_advisor:"Transport Advisor", crowd_density:"Crowd Density", incident_report:"Incident Report", volunteer_briefing:"Volunteer Briefing", loading:"Loading...", error_retry:"Try Again", language:"Language", home:"Home", get_started:"Get Started", powered_by_ai:"Powered by Gemini AI", navigation_help:"Navigation Help", food_beverage:"Food & Beverage", seat_finder:"Seat Finder", emergency:"Emergency", nearby_facilities:"Nearby Facilities", generating:"Generating...", copy:"Copy", submit:"Submit", report_incident:"Report Incident", active_incidents:"Active Incidents", resolve:"Resolve", severity:"Severity", location:"Location", description:"Description" },
  es: { welcome:"Bienvenido a StadiumIQ", fan_assistant:"Asistente de Fans", staff_portal:"Portal del Personal", accessibility:"Accesibilidad", chat_placeholder:"Pregúntame algo sobre el estadio...", send:"Enviar", stadium_select:"Seleccionar Estadio", your_role:"Tu Rol", fan:"Fan", volunteer:"Voluntario", staff:"Personal", transport_advisor:"Asesor de Transporte", crowd_density:"Densidad de Multitud", incident_report:"Reporte de Incidente", volunteer_briefing:"Briefing de Voluntario", loading:"Cargando...", error_retry:"Intentar de Nuevo", language:"Idioma", home:"Inicio", get_started:"Comenzar", powered_by_ai:"Impulsado por Gemini AI", navigation_help:"Ayuda de Navegación", food_beverage:"Comida y Bebida", seat_finder:"Buscador de Asiento", emergency:"Emergencia", nearby_facilities:"Instalaciones Cercanas", generating:"Generando...", copy:"Copiar", submit:"Enviar", report_incident:"Reportar Incidente", active_incidents:"Incidentes Activos", resolve:"Resolver", severity:"Severidad", location:"Ubicación", description:"Descripción" },
  fr: { welcome:"Bienvenue sur StadiumIQ", fan_assistant:"Assistant Fan", staff_portal:"Portail Personnel", accessibility:"Accessibilité", chat_placeholder:"Posez-moi une question sur le stade...", send:"Envoyer", stadium_select:"Sélectionner le Stade", your_role:"Votre Rôle", fan:"Fan", volunteer:"Bénévole", staff:"Personnel", transport_advisor:"Conseiller Transport", crowd_density:"Densité de Foule", incident_report:"Rapport d'Incident", volunteer_briefing:"Briefing Bénévole", loading:"Chargement...", error_retry:"Réessayer", language:"Langue", home:"Accueil", get_started:"Commencer", powered_by_ai:"Propulsé par Gemini AI", navigation_help:"Aide Navigation", food_beverage:"Nourriture & Boissons", seat_finder:"Chercher Siège", emergency:"Urgence", nearby_facilities:"Installations Proches", generating:"Génération...", copy:"Copier", submit:"Soumettre", report_incident:"Signaler Incident", active_incidents:"Incidents Activos", resolve:"Résoudre", severity:"Sévérité", location:"Localisation", description:"Description" },
  ar: { welcome:"مرحباً بك في StadiumIQ", fan_assistant:"مساعد المشجعين", staff_portal:"بوابة الموظفين", accessibility:"إمكانية الوصول", chat_placeholder:"اسألني أي شيء عن الملعب...", send:"إرسال", stadium_select:"اختر الملعب", your_role:"دورك", fan:"مشجع", volunteer:"متطوع", staff:"موظف", transport_advisor:"مستشار النقل", crowd_density:"كثافة الحشود", incident_report:"تقرير الحوادث", volunteer_briefing:"إحاطة المتطوع", loading:"جار التحميل...", error_retry:"حاول مرة أخرى", language:"اللغة", home:"الرئيسية", get_started:"ابدأ", powered_by_ai:"مدعوم بـ Gemini AI", navigation_help:"مساعدة التنقل", food_beverage:"طعام ومشروبات", seat_finder:"البحث عن مقعد", emergency:"طوارئ", nearby_facilities:"المرافق القريبة", generating:"يتم التوليد...", copy:"نسخ", submit:"إرسال", report_incident:"الإبلاغ عن حادثة", active_incidents:"الحوادث النشطة", resolve:"حل", severity:"الخطورة", location:"الموقع", description:"الوصف" },
  pt: { welcome:"Bem-vindo ao StadiumIQ", fan_assistant:"Assistente do Torcedor", staff_portal:"Portal da Equipe", accessibility:"Acessibilidade", chat_placeholder:"Pergunte-me qualquer coisa sobre o estádio...", send:"Enviar", stadium_select:"Selecionar Estádio", your_role:"Seu Papel", fan:"Torcedor", volunteer:"Voluntário", staff:"Equipe", transport_advisor:"Conselheiro de Transporte", crowd_density:"Densidade da Multidão", incident_report:"Relatório de Incidente", volunteer_briefing:"Briefing do Voluntário", loading:"Carregando...", error_retry:"Tentar Novamente", language:"Idioma", home:"Início", get_started:"Começar", powered_by_ai:"Powered by Gemini AI", navigation_help:"Ajuda de Navegação", food_beverage:"Comida e Bebida", seat_finder:"Buscador de Assento", emergency:"Emergência", nearby_facilities:"Instalações Próximas", generating:"Gerando...", copy:"Copiar", submit:"Enviar", report_incident:"Reportar Incidente", active_incidents:"Incidentes Ativos", resolve:"Resolver", severity:"Severidade", location:"Localização", description:"Descrição" }
};
export const t = (lang, key) => translations[lang]?.[key] || translations.en[key] || key;
export default translations;''',
    "frontend/playwright.config.js": '''import { defineConfig } from '@playwright/test';
export default defineConfig({
  testDir: './tests',
  use: { baseURL: 'http://localhost:4173' },
  webServer: { command: 'npm run preview', port: 4173, reuseExistingServer: true },
});'''
}

for path, content in files.items():
    full_path = os.path.join(base_dir, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("Frontend files generated successfully!")
