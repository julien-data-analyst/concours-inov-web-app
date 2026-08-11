import { $fetch } from 'ofetch'
import { useRuntimeConfig } from '#app'

// Composable générique pour appeler l'API backend (FastAPI).
// Les stores l'utilisent pour leurs appels précis (ex: useProjectsStore, useThemesStore).
export function useApi() {
  const config = useRuntimeConfig()

  const callApi = (endpoint, options = {}) => {
    return $fetch(endpoint, {
      baseURL: config.public.apiBase,
      ...options,
    })
  }

  return { callApi }
}
