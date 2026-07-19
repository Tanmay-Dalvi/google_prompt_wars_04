import React, { createContext, useContext, useState, useEffect, useMemo, useCallback } from 'react';
import { apiUrl } from '../utils/api';
import { t } from '../utils/i18n';

const AppContext = createContext();

export const AppProvider = ({ children }) => {
  const [language, setLanguage] = useState('en');
  const [userRole, setUserRole] = useState('fan'); // fan, volunteer, staff
  const [selectedStadium, setSelectedStadium] = useState('');
  const [stadiums, setStadiums] = useState([]);
  const [isStadiumsLoading, setIsStadiumsLoading] = useState(true);
  const [stadiumsError, setStadiumsError] = useState('');

  useEffect(() => {
    const controller = new AbortController();
    setIsStadiumsLoading(true);
    setStadiumsError('');

    fetch(apiUrl('/chat/stadiums'), { signal: controller.signal })
      .then((res) => {
        if (!res.ok) {
          throw new Error(`Failed to load stadiums (HTTP ${res.status})`);
        }
        return res.json();
      })
      .then(data => {
        if (data && data.length > 0) {
          setStadiums(data);
          setSelectedStadium((current) => current || data[0].id);
        } else {
          setStadiumsError('No stadium data available right now.');
        }
      })
      .catch((err) => {
        if (err.name !== 'AbortError') {
          setStadiumsError('Failed to load stadiums. Please refresh and try again.');
          console.error('Failed to load stadiums:', err);
        }
      })
      .finally(() => {
        setIsStadiumsLoading(false);
      });

    return () => controller.abort();
  }, []);

  const translate = useCallback((key) => t(language, key), [language]);
  const selectedStadiumDetails = useMemo(
    () => stadiums.find((stadium) => stadium.id === selectedStadium) || null,
    [stadiums, selectedStadium]
  );

  const value = useMemo(
    () => ({
      language,
      setLanguage,
      userRole,
      setUserRole,
      selectedStadium,
      setSelectedStadium,
      selectedStadiumDetails,
      stadiums,
      isStadiumsLoading,
      stadiumsError,
      t: translate
    }),
    [language, userRole, selectedStadium, selectedStadiumDetails, stadiums, isStadiumsLoading, stadiumsError, translate]
  );

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
};

export const useApp = () => useContext(AppContext);
