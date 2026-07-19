import { defineConfig } from 'vite'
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
})