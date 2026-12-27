import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

const isStatic = process.env.VITE_STATIC_MODE === 'true'

export default defineConfig({
  base: isStatic ? './' : '/',
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8742',
        changeOrigin: true,
      },
    },
  },
})
