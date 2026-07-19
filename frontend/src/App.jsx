import React, { Suspense } from 'react';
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
