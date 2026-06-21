/** @type {import('tailwindcss').Config} */
export default {
  content: [    './app.vue',
    './components/**/*.{vue,js,ts}',
    './layouts/**/*.vue',
    './pages/**/*.vue',
    './composables/**/*.{js,ts}',
    './plugins/**/*.{js,ts}',],
  theme: {
    extend: {
      colors: {
        'cacao-150' : '#402A20',
        'cacao-500' : '#986B55',
        'cacao-neon' : '#FFCAAD',
        'saphir-150' : '#082383',
        'saphir-500' : '#4A6AEF',
        'ardoise-500' : '#6C768B',
        'ardoise-150' : '#2A2F3D',
        'coquelicot-150' : '#64070E',
        'coquelicot-500' : '#E22734',
        'coquelicot-850' : '#FFBEB8',
        'principales-bleu' : '#000091',
        'principales-blanc' : '#FFFFFF',
        'principales-rouge' : '#E1000F',
        'fougere-150' : '#18360D',
        'fourgere-500' : '#588125',
        'guimauve-neon' : '#FFACDB',
        'cannelle-500' : '#AD6055',
        'cannelle-150' : '#4A2521'
      },
    },
  },
  darkMode: 'class',
  plugins: [],
}
