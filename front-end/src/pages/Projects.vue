<script setup>

// Importation des différentes instances
import { onMounted, ref, computed } from 'vue'
import { fetchProjects } from '@/service/api';
import ProjectCard from '@/components/ProjectCard.vue';
import '@/css/Home.css';

// Définition des différentes variables pour récupérer les informations de chargement et de téléchargement
const error = ref(null)
const loading = ref(true)

// Définition 
const searchQuery = ref('')

// Définition de la variable d'instance de projects
const projects = ref([])

// Requête API, si pas d'erreurs
onMounted(async () => {
    try {
    const res = await fetchProjects()
    projects.value = res
    }
    catch (err){
        console.error('Error fetching projects : ', err)
        error.value = 'Failed to load projects'
    } finally {
        loading.value = false
    }

})

// Filtrer le projet selon la recherche dans le texte (computed = startsWith, sans rechargement de page)
const filteredProjects = computed(() => {
  if (!searchQuery.value) return projects.value
  return projects.value.filter((project) =>
    project.name.toLowerCase().startsWith(searchQuery.value.toLowerCase())
  )
})

// Gestion du submit du formulaire
const handleSearch = (e) => {
    e.preventDefault() // Empêche le rechargement de la page
    alert(searchQuery.value)
}
</script>

<template>

<h1>Liste des Projets</h1>

<div class="home">
    <form @submit="handleSearch" class="search-form">
      <input
        type="text"
        placeholder="Search for projects..."
        class="search-input"
        v-model="searchQuery"
      />
      <button type="submit">Search</button>
    </form>

    <div v-if="loading">Loading...</div>
    <div v-else-if="error">{{ error }}</div>

    <ProjectCard 
        v-for="project in filteredProjects"
        :key="project.id"
        :project="project"
    />
</div>
</template>
