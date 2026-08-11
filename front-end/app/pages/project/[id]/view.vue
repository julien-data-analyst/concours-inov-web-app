<script setup>
import { computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import ProjectCard from '~/components/ProjectCard.vue'
import { useProjectsStore } from '~/stores/projects'

const route = useRoute()
const projectsStore = useProjectsStore()

onMounted(() => {
  projectsStore.fetchProjects()
})

const project = computed(() => projectsStore.getProjectById(route.params.id))
</script>

<template>
<div class="px-6 py-8">
  <div v-if="!projectsStore.fetched && !projectsStore.error" class="py-12 text-center text-ardoise-500">
    Chargement du projet...
  </div>

  <div v-else-if="projectsStore.error" class="py-12 text-center text-coquelicot-500">
    {{ projectsStore.error }}
  </div>

  <div v-else-if="!project" class="py-12 text-center text-ardoise-500">
    Ce projet est introuvable.
  </div>

  <ProjectCard v-else :project="project" variant="detail" />
</div>
</template>
