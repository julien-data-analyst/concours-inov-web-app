<script setup>
import { computed } from 'vue' 
// importer le fichier CSS nécessaire pour la mise en forme
import '@/css/ProjectCard.css'

// Définie le type d'attribut que va avoir le projet
const props = defineProps({ // Dépend d'une prop
  project: {
    type: Object,
    required: true
  }
})

// permet de créer l'url
const url_icon = computed(() => {
  return `${props.project.theme.general_theme}_icon.png`
})
</script>

<template>
<div className="project-card">
    <div class="project-poster">
      <img
        :src="url_icon"
        :alt="props.project.theme.general_theme"
      />
    </div>

        <div className="project-info">
            <h3>{{project.name}}</h3>
            <h4>{{project.company.name}}</h4>
            <p>Vague : {{project.vague}}</p>
            <p> Année de réalisation : {{project.beginning_year}} - {{project.ending_year}}</p>
            <p> Montant du projet : {{project.project_amount}} € / Montant de l'aide : {{project.project_allowance}} € </p>
        </div>
    </div>
</template>

<style scoped>
</style>