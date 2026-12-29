import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

export default defineConfig({
  plugins: [react()],
  server: {
    // In development the API runs separately; /api requests are forwarded to it.
    proxy: { '/api': process.env.API_PROXY || 'http://localhost:8000' },
  },
});
