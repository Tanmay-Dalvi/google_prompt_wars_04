export default {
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
}