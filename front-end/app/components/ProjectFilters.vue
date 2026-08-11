<script setup>
import { computed, onMounted, watch } from 'vue'
import { useCompetitionsStore } from '~/stores/competitions'
import { useThemesStore } from '~/stores/themes'

// Ces v-model correspondent exactement aux paramètres du backend
// (ProjectFilters : proj_name, comp_name, begin_year, ending_year, vague, gen_theme, theme).
const name = defineModel('name', { default: '' })
const compName = defineModel('compName', { default: '' })
const beginYear = defineModel('beginYear', { default: null })
const endingYear = defineModel('endingYear', { default: null })
const vague = defineModel('vague', { default: null })
const generalTheme = defineModel('generalTheme', { default: null })
const theme = defineModel('theme', { default: null })

const competitionsStore = useCompetitionsStore()
const themesStore = useThemesStore()

onMounted(() => {
  competitionsStore.fetchCompetitions()
  themesStore.fetchThemes()
})

const vagueOptions = computed(() => competitionsStore.vagues)
const generalThemeOptions = computed(() => themesStore.generalThemes)
const themeOptions = computed(() => themesStore.specificThemesFor(generalTheme.value))

const hasActiveFilters = computed(
  () =>
    !!name.value ||
    !!compName.value ||
    beginYear.value !== null ||
    endingYear.value !== null ||
    vague.value !== null ||
    !!generalTheme.value ||
    !!theme.value
)

// Le thème spécifique n'a plus de sens s'il ne correspond plus au thème général choisi
watch(generalTheme, () => {
  theme.value = null
})

function resetFilters() {
  name.value = ''
  compName.value = ''
  beginYear.value = null
  endingYear.value = null
  vague.value = null
  generalTheme.value = null
  theme.value = null
}

const labelClass = 'text-xs font-semibold uppercase tracking-wide text-ardoise-150 dark:text-ardoise-500'
const controlClass =
  'rounded-md border border-ardoise-500 bg-principales-blanc px-3 py-2 text-sm text-ardoise-150 focus:border-saphir-500 focus:outline-none focus:ring-2 focus:ring-saphir-500'
</script>

<template>
  <div class="border-b border-ardoise-500 bg-principales-blanc px-6 py-4">
    <div class="flex flex-wrap items-end gap-4">
      <div class="flex min-w-[200px] flex-1 flex-col gap-1">
        <label :class="labelClass" for="filter-name">Nom du projet</label>
        <input
          id="filter-name"
          v-model="name"
          type="text"
          placeholder="Rechercher un projet..."
          :class="controlClass"
        />
      </div>

      <div class="flex min-w-[200px] flex-1 flex-col gap-1">
        <label :class="labelClass" for="filter-comp-name">Entreprise</label>
        <input
          id="filter-comp-name"
          v-model="compName"
          type="text"
          placeholder="Rechercher une entreprise..."
          :class="controlClass"
        />
      </div>

      <div class="flex w-28 flex-col gap-1">
        <label :class="labelClass" for="filter-begin-year">Année de début</label>
        <input
          id="filter-begin-year"
          v-model.number="beginYear"
          type="number"
          placeholder="À partir de"
          :class="controlClass"
        />
      </div>

      <div class="flex w-28 flex-col gap-1">
        <label :class="labelClass" for="filter-ending-year">Année de fin</label>
        <input
          id="filter-ending-year"
          v-model.number="endingYear"
          type="number"
          placeholder="Jusqu'à"
          :class="controlClass"
        />
      </div>

      <div class="flex flex-col gap-1">
        <label :class="labelClass" for="filter-vague">Vague</label>
        <select id="filter-vague" v-model.number="vague" :class="controlClass">
          <option :value="null">Toutes</option>
          <option v-for="v in vagueOptions" :key="v" :value="v">Vague {{ v }}</option>
        </select>
      </div>

      <div class="flex flex-col gap-1">
        <label :class="labelClass" for="filter-general-theme">Thème général</label>
        <select id="filter-general-theme" v-model="generalTheme" :class="controlClass">
          <option :value="null">Tous</option>
          <option v-for="gt in generalThemeOptions" :key="gt" :value="gt" class="capitalize">
            {{ gt }}
          </option>
        </select>
      </div>

      <div class="flex flex-col gap-1">
        <label :class="labelClass" for="filter-theme">Thème spécifique</label>
        <select id="filter-theme" v-model="theme" :class="controlClass">
          <option :value="null">Tous</option>
          <option v-for="t in themeOptions" :key="t" :value="t" class="capitalize">
            {{ t }}
          </option>
        </select>
      </div>

      <button
        type="button"
        :disabled="!hasActiveFilters"
        class="rounded-md border border-ardoise-500 px-4 py-2 text-sm font-semibold text-ardoise-150 transition-colors hover:border-coquelicot-500 hover:text-coquelicot-500 disabled:cursor-not-allowed disabled:opacity-40 disabled:hover:border-ardoise-500 disabled:hover:text-ardoise-150"
        @click="resetFilters"
      >
        Réinitialiser
      </button>
    </div>
  </div>
</template>
