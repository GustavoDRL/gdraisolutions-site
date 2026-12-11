<script setup lang="ts">
import { onMounted } from 'vue';
import AppHeader from './components/layout/AppHeader.vue';
import HeroSection from './components/sections/HeroSection.vue';
import ServicesSection from './components/sections/ServicesSection.vue';
import SolutionsShowcase from './components/sections/SolutionsShowcase.vue';
import ApproachComparison from './components/sections/ApproachComparison.vue';
import TechArchitectureSection from './components/sections/TechArchitectureSection.vue';
import ContactSection from './components/sections/ContactSection.vue';
import AppFooter from './components/layout/AppFooter.vue';
import { useScrollDecode } from './composables/useScrollDecode';

useScrollDecode();

onMounted(() => {
  document.body.classList.add('crt-overlay');
});
</script>

<template>
  <div class="app-root">
    <AppHeader />
    <main>
      <HeroSection />
      <ServicesSection />
      <SolutionsShowcase />
      <ApproachComparison />
      <TechArchitectureSection />
      <ContactSection />
    </main>
    <AppFooter />
  </div>
</template>

<style scoped>
.app-root {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

main {
  flex: 1;
}
</style>
