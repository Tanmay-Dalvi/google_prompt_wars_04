import React, { createContext, useContext, useState, useEffect } from 'react';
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
