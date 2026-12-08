import { resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

const root = resolve(fileURLToPath(new URL('.', import.meta.url)))

const page = (name) => resolve(root, name)

// MPA: cada .html da raiz é uma entrada. base './' permite servir a
// pasta maps/ em subcaminho (ex.: GitHub Pages) sem caminhos absolutos.
export default defineConfig({
  base: './',
  plugins: [react()],
  build: {
    outDir: 'dist',
    emptyOutDir: true,
    rollupOptions: {
      input: {
        main: page('index.html'),
        escolas: page('escolas.html'),
        logistica: page('logistica.html'),
        erro404: page('404.html'),
        erro402: page('402.html'),
      },
    },
  },
})
