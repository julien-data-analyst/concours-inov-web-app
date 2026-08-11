<script setup>
import { computed, ref, watch } from 'vue'

const props = defineProps({
  theme: {
    type: String,
    default: '',
  },
  size: {
    type: [Number, String],
    default: 48,
  },
})

const FALLBACK_ICON = '/french fab_icon.svg'

const src = ref(props.theme ? `/${encodeURIComponent(props.theme)}_icon.svg` : FALLBACK_ICON)

watch(
  () => props.theme,
  (theme) => {
    src.value = theme ? `/${encodeURIComponent(theme)}_icon.svg` : FALLBACK_ICON
  }
)

const alt = computed(() => (props.theme ? `Thème ${props.theme}` : 'Thème du projet'))

function onError() {
  src.value = FALLBACK_ICON
}
</script>

<template>
  <img
    :src="src"
    :alt="alt"
    :width="size"
    :height="size"
    class="object-contain"
    @error="onError"
  />
</template>
