<script setup>
import { computed } from 'vue'
import { Icon } from '@iconify/vue'
import ThemeIcon from '~/components/ThemeIcon.vue'

// Ce composant a deux variantes :
// - "list" (par défaut) : ligne pleine largeur affichée sur /projects, cliquable
// - "detail" : bloc affiché sur la page /project/:id/view, sans lien englobant
const props = defineProps({
  project: {
    type: Object,
    required: true,
  },
  variant: {
    type: String,
    default: 'list',
    validator: (value) => ['list', 'detail'].includes(value),
  },
})

const currencyFormatter = new Intl.NumberFormat('fr-FR', {
  style: 'currency',
  currency: 'EUR',
  maximumFractionDigits: 0,
})

function formatAmount(value) {
  return value != null ? currencyFormatter.format(value) : 'Non communiqué'
}

// N'affiche que ce qui existe : les deux années, une seule, ou rien du tout
const yearRange = computed(() => {
  const { beginning_year: begin, ending_year: end } = props.project
  if (begin && end) return `${begin} - ${end}`
  if (begin) return `${begin}`
  if (end) return `${end}`
  return ''
})

// Saute une ligne après un point ou un ":" (mais pas dans un nombre du type "3.5" ou une heure "10:30",
// grâce à l'espace exigé après la ponctuation) pour aérer les longs paragraphes (utilisé avec whitespace-pre-line)
function withLineBreaksAfterPunctuation(text) {
  return text ? text.replace(/([.:])\s+/g, '$1\n') : text
}

const formattedDescription = computed(() => withLineBreaksAfterPunctuation(props.project.description))
const formattedActivity = computed(() => withLineBreaksAfterPunctuation(props.project.company?.activity))
</script>

<template>
  <NuxtLink
    v-if="variant === 'list'"
    :to="`/project/${project.id}/view`"
    class="flex w-full items-center gap-4 border-b border-ardoise-500 bg-principales-blanc px-6 py-4 no-underline transition-colors hover:bg-cacao-neon/20"
  >
    <ThemeIcon :theme="project.theme?.general_theme" :size="56" class="shrink-0" />

    <div class="min-w-0 flex-1">
      <div class="flex flex-wrap items-baseline gap-x-2">
        <h3 class="truncate text-base font-bold text-ardoise-150">{{ project.name }}</h3>
        <span class="text-sm text-ardoise-500">{{ project.company?.name }}</span>
      </div>
      <p class="mt-1 line-clamp-2 text-sm text-ardoise-150">
        {{ project.description }}
      </p>
    </div>

    <div class="hidden shrink-0 flex-col items-end gap-1 text-right sm:flex">
      <span class="rounded-full bg-saphir-150 px-3 py-1 text-xs font-semibold text-principales-blanc">
        Vague {{ project.vague }}
      </span>
      <span v-if="yearRange" class="text-xs text-ardoise-500">{{ yearRange }}</span>
      <span class="text-sm font-semibold text-cannelle-500">{{ formatAmount(project.project_amount) }}</span>
    </div>
  </NuxtLink>

  <div v-else class="flex flex-col gap-4">
    <div class="flex justify-end">
      <NuxtLink
        to="/Projects"
        class="flex items-center gap-1.5 rounded-md border border-ardoise-500 px-4 py-2 text-sm font-semibold text-ardoise-150 no-underline transition-colors hover:border-saphir-500 hover:text-saphir-150"
      >
        <Icon icon="mdi:arrow-left" width="18" height="18" />
        Retour
      </NuxtLink>
    </div>

    <div class="grid grid-cols-1 gap-8 md:grid-cols-[220px_1fr]">
      <header class="md:col-span-2">
        <div class="flex items-center gap-4">
          <ThemeIcon :theme="project.theme?.general_theme" :size="64" class="shrink-0" />
          <h1 class="text-2xl font-bold text-ardoise-150">
            {{ project.name }}
            <span v-if="yearRange" class="text-lg font-normal text-ardoise-500">({{ yearRange }})</span>
          </h1>
        </div>
      </header>

      <aside class="flex flex-col gap-4">
        <div class="rounded-lg border border-ardoise-500 bg-principales-blanc p-4">
          <p class="text-xs font-semibold uppercase tracking-wide text-ardoise-500">Vague</p>
          <p class="mt-1 text-lg font-bold text-saphir-150">Vague {{ project.vague }}</p>
        </div>
        <div class="rounded-lg border border-ardoise-500 bg-principales-blanc p-4">
          <p class="text-xs font-semibold uppercase tracking-wide text-ardoise-500">Montant du projet</p>
          <p class="mt-1 text-lg font-bold text-cannelle-500">{{ formatAmount(project.project_amount) }}</p>
        </div>
        <div class="rounded-lg border border-ardoise-500 bg-principales-blanc p-4">
          <p class="text-xs font-semibold uppercase tracking-wide text-ardoise-500">Montant de l'aide</p>
          <p class="mt-1 text-lg font-bold text-cannelle-500">{{ formatAmount(project.project_allowance) }}</p>
        </div>
      </aside>

      <div class="flex flex-col gap-6">
        <section>
          <h2 class="text-sm font-semibold uppercase tracking-wide text-ardoise-500">Description du projet</h2>
          <p class="mt-2 whitespace-pre-line text-ardoise-150">
            {{ formattedDescription || 'Aucune description disponible.' }}
          </p>
        </section>

        <section>
          <h2 class="text-sm font-semibold uppercase tracking-wide text-ardoise-500">L'entreprise — {{ project.company?.name }}</h2>
          <p class="mt-2 whitespace-pre-line text-ardoise-150">
            {{ formattedActivity || 'Aucune description disponible.' }}
          </p>
        </section>
      </div>
    </div>
  </div>
</template>
