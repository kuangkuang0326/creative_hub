import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    host: '::',
    port: 5173,
    strictPort: true,
    proxy: {
      '/api': 'http://[::1]:5174'
    }
  },
  preview: {
    host: '::',
    port: 4173,
    strictPort: true
  }
})
