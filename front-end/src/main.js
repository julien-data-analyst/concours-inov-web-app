// import './assets/main.css'

import { createApp } from 'vue'
import App from './App.vue'
import router from './router'

createApp(App)
    .use(router) // Pour utiliser les routes créées dans index.js (Vue Router)
    .mount('#app') // Déployer l'application
