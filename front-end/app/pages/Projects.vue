<script setup>
import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import ProjectFilters from '~/components/ProjectFilters.vue'
import ProjectCard from '~/components/ProjectCard.vue'
import { useProjectsStore } from '~/stores/projects'

const projectsStore = useProjectsStore()

const name = ref('')
const compName = ref('')
const beginYear = ref(null)
const endingYear = ref(null)
const vague = ref(null)
const generalTheme = ref(null)
const theme = ref(null)

// Traduit l'état des filtres en query params attendus par /projects/ (ProjectFilters côté backend)
const activeFilters = computed(() => {
  const filters = {}
  if (name.value.trim()) filters.proj_name = name.value.trim()
  if (compName.value.trim()) filters.comp_name = compName.value.trim()
  if (beginYear.value !== null) filters.begin_year = beginYear.value
  if (endingYear.value !== null) filters.ending_year = endingYear.value
  if (vague.value !== null) filters.vague = vague.value
  if (generalTheme.value) filters.gen_theme = generalTheme.value
  if (theme.value) filters.theme = theme.value
  return filters
})

let debounceTimer = null

function scheduleFetch() {
  clearTimeout(debounceTimer)
  debounceTimer = setTimeout(() => {
    projectsStore.fetchProjects(activeFilters.value)
  }, 300)
}

watch(activeFilters, scheduleFetch, { deep: true })

onMounted(() => {
  projectsStore.fetchProjects(activeFilters.value)
})

onUnmounted(() => {
  clearTimeout(debounceTimer)
})
</script>

<template>
<div>
  <ProjectFilters
    v-model:name="name"
    v-model:comp-name="compName"
    v-model:begin-year="beginYear"
    v-model:ending-year="endingYear"
    v-model:vague="vague"
    v-model:general-theme="generalTheme"
    v-model:theme="theme"
  />

  <div class="px-6 py-4">
    <h1 class="text-xl font-bold text-ardoise-150">Liste des projets</h1>

    <p v-if="projectsStore.fetched && !projectsStore.error" class="mt-1 text-sm text-ardoise-500">
      {{ projectsStore.projects.length }} projet{{ projectsStore.projects.length > 1 ? 's' : '' }} trouvé{{ projectsStore.projects.length > 1 ? 's' : '' }}
    </p>
  </div>

  <div v-if="projectsStore.loading || !projectsStore.fetched" class="px-6 py-12 text-center text-ardoise-500">
    Chargement des projets...
  </div>

  <div v-else-if="projectsStore.error" class="px-6 py-12 text-center text-coquelicot-500">
    {{ projectsStore.error }}
  </div>

  <div v-else-if="projectsStore.projects.length === 0" class="px-6 py-12 text-center text-ardoise-500">
    Aucun projet ne correspond à ces critères.
  </div>

  <div v-else class="flex flex-col">
    <ProjectCard
      v-for="project in projectsStore.projects"
      :key="project.id"
      :project="project"
    />
  </div>
</div>
</template>
