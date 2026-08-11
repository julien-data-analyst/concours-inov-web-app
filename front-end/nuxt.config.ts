export default defineNuxtConfig({
  compatibilityDate: '2025-07-15',
  devtools: { enabled: true },
  css: ['~/assets/css/main.css'],
  modules: [
    '@nuxtjs/tailwindcss',
    '@nuxt/eslint',
    '@nuxt/image',
    '@nuxt/icon',
    '@vite-pwa/nuxt',
    '@pinia/nuxt',
  ],
  tailwindcss: {
    configPath: '~/tailwind.config.ts',
  },
  runtimeConfig: {
    public: {
      apiBase: process.env.VITE_API_URL || 'http://localhost:8000',
    },
  },
  workbox: {
      navigateFallback: '/',
      globPatterns: ['**/*.{js,css,html,png,svg,ico}'],
    },
    client: { installPrompt: true },
  }
)