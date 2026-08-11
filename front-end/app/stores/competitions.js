import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { useApi } from '~/composables/useApi'

// Store dédié aux compétitions (vagues) : alimente le menu déroulant "Vague" du bloc
// de filtres indépendamment de la liste de projets, qui est elle-même filtrée côté backend.
export const useCompetitionsStore = defineStore('competitions', () => {
  const { callApi } = useApi()

  const competitions = ref([])
  const loading = ref(false)
  const error = ref(null)
  const fetched = ref(false)

  const vagues = computed(() =>
    [...new Set(competitions.value.map((c) => c.vague))].sort((a, b) => a - b)
  )

  async function fetchCompetitions({ force = false } = {}) {
    if (fetched.value && !force) return

    loading.value = true
    error.value = null

    try {
      competitions.value = await callApi('/competitions/')
      fetched.value = true
    } catch {
      error.value = "Impossible de récupérer la liste des vagues."
    } finally {
      loading.value = false
    }
  }

  return { competitions, loading, error, fetched, vagues, fetchCompetitions }
})
