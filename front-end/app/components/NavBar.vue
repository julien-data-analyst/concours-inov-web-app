<script setup>
import NavLink from './Links/NavLink.vue';
</script>

<template>
  <nav class="navbar navbar-expand-lg text-uppercase bg-principales-blanc py-3 border-b border-ardoise-500">
    <div class="flex items-center w-full">
      <!-- Logo -->
      <a href="https://www.enseignementsup-recherche.gouv.fr/fr/rechercher-une-publication/collection_title/accueil-collection.i-nov-laureats-du-concours-d-innovation?page=1">
        <img
          src="/icone_gouv.png"
          width="100"
          height="50"
          alt="icone_gouvernement"
          class="flex-shrink-0"
        />
      </a>

      <!-- Titre -->
      <RouterLink
        to="/Home"
        class="text-black no-underline whitespace-nowrap font-bold text-xl mx-6"
      >
        CONCOURS I-NOV
      </RouterLink>

      <!-- Liens de navigation : répartis équitablement -->
      <div class="flex flex-1 h-full">
        <NavLink to="/home" label="Accueil" iconName="mdi:home" />
        <NavLink to="/projects" label="Projets" iconName="mdi:folder-multiple-outline" />
        <NavLink to="/dashboard" label="Tableau de bord" iconName="mdi:view-dashboard" />
      </div>
    </div>
  </nav>
</template>