import { defineConfig } from 'vite'
import { fileURLToPath } from 'node:url'

export default defineConfig({
  base: './',
  server: { fs: { allow: [fileURLToPath(new URL('..', import.meta.url))] } },
  build: {
    outDir: '../docs/studio',
    emptyOutDir: true,
    chunkSizeWarningLimit: 1500
  }
})
