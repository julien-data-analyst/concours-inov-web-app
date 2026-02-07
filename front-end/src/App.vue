<script setup>
import Header from './components/Header.vue';
import { ref, computed } from 'vue'

</script>

<template>
  
  <Header />

  <main class="bg-gradient-info text-dark">
    <RouterView />
  </main>
</template>

