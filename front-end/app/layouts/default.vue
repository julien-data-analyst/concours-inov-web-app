<script setup lang="ts">
import Header from '@/components/Header.vue';
</script>

<template>

  <!-- Main content: offset by sidebar width on desktop -->
  <main class="lg:ml-64 h-screen flex flex-col overflow-hidden">
    <Header />
    <div class="flex-1 min-h-0 overflow-y-auto bg-sup-gray dark:bg-gray-950">
      <slot />
    </div>
  </main>

</template>