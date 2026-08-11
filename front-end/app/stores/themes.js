import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { useApi } from '~/composables/useApi'

// Store dédié aux thèmes : alimente les deux menus déroulants du bloc de filtres
// (thème général puis thème spécifique, filtré en fonction du thème général choisi).
export const useThemesStore = defineStore('themes', () => {
  const { callApi } = useApi()

  const themes = ref([])
  const loading = ref(false)
  const error = ref(null)
  const fetched = ref(false)

  const generalThemes = computed(() =>
    [...new Set(themes.value.map((t) => t.general_theme))].sort((a, b) =>
      a.localeCompare(b, 'fr')
    )
  )

  function specificThemesFor(generalTheme) {
    const list = generalTheme
      ? themes.value.filter((t) => t.general_theme === generalTheme)
      : themes.value

    return [...new Set(list.map((t) => t.theme))].sort((a, b) => a.localeCompare(b, 'fr'))
  }

  async function fetchThemes({ force = false } = {}) {
    if (fetched.value && !force) return

    loading.value = true
    error.value = null

    try {
      themes.value = await callApi('/themes/')
      fetched.value = true
    } catch {
      error.value = "Impossible de récupérer la liste des thèmes."
    } finally {
      loading.value = false
    }
  }

  return { themes, loading, error, fetched, generalThemes, specificThemesFor, fetchThemes }
})
