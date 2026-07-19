/**
 * Centralized API URL helper for StadiumIQ.
 * Uses VITE_API_URL environment variable — never hardcodes localhost.
 */
const API_BASE = import.meta.env.VITE_API_URL || '';
export const apiUrl = (path) => `${API_BASE}${path}`;
export default apiUrl;