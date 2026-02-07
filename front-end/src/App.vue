<script setup>
import Header from './components/Header.vue';
import { ref, computed } from 'vue'

</script>

<template>
  
  <Header />

  <main>
    <RouterView />
  </main>
</template>

<style scoped>
</style>
