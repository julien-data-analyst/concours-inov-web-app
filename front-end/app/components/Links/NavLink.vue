<template>
  <RouterLink
    :to="to"
    class="flex-1 flex flex-col items-center justify-center gap-1 py-3 text-center text-sm font-semibold no-underline border-t-[3px] transition-colors duration-200"
    :class="isActive
      ? 'border-saphir-150 text-saphir-150'
      : 'border-transparent text-principales-bleu hover:border-principales-rouge hover:text-principales-rouge'"
  >
        <Icon :icon="iconName" width="22" height="22" />

    <span>{{ label }}</span>
  </RouterLink>
</template>

<script setup>
import { Icon } from '@iconify/vue';
import { useRoute } from 'vue-router';
import { computed } from 'vue';

const props = defineProps({
  to: {
    type: [String, Object],
    required: true,
  },
  label: {
    type: String,
    required: true,
  },
  icon: {
  type: [Object, Function],
  default: null,
  },
  iconName: {
    type: String,
    default: null,
  },
  activeClass: {
    type: String,
    default: 'bg-sup-light-blue dark:bg-gray-700 !font-semibold'
  }
})

const route = useRoute();
const isActive = computed(() => route.path === props.to);
</script>