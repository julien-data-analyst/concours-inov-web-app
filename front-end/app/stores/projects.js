import { defineStore } from 'pinia'
import { ref } from 'vue'
import { useApi } from '~/composables/useApi'

// Store dédié aux projets : appelle /projects/ avec les filtres en query params
// (le filtrage est délégué au backend, mis en cache côté backend).
export const useProjectsStore = defineStore('projects', () => {
  const { callApi } = useApi()

  const projects = ref([])
  const loading = ref(false)
  const error = ref(null)
  const fetched = ref(false)

  async function fetchProjects(filters = {}) {
    loading.value = true
    error.value = null

    try {
      projects.value = await callApi('/projects/', { query: filters })
      fetched.value = true
    } catch {
      error.value = "Impossible de récupérer la liste des projets."
    } finally {
      loading.value = false
    }
  }

  function getProjectById(id) {
    return projects.value.find((p) => p.id === Number(id))
  }

  return { projects, loading, error, fetched, fetchProjects, getProjectById }
})
