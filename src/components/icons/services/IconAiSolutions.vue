<script setup lang="ts">
interface Props {
  size?: number | string;
  strokeWidth?: number | string;
  accent?: boolean;
}

withDefaults(defineProps<Props>(), {
  size: 48,
  strokeWidth: 2,
  accent: true
});
</script>

<template>
  <svg
    :width="size"
    :height="size"
    viewBox="0 0 48 48"
    fill="none"
    xmlns="http://www.w3.org/2000/svg"
    :stroke-width="strokeWidth"
    stroke="currentColor"
    stroke-linecap="round"
    stroke-linejoin="round"
    aria-hidden="true"
  >
    <!-- Malha de inferência hexagonal -->
    <polygon
      points="24,6 39,14.5 39,33.5 24,42 9,33.5 9,14.5"
      vector-effect="non-scaling-stroke"
    />
    <!-- Conexões neurais internas -->
    <line x1="24" y1="6" x2="24" y2="19" vector-effect="non-scaling-stroke" />
    <line x1="9" y1="14.5" x2="19.5" y2="21.5" vector-effect="non-scaling-stroke" />
    <line x1="39" y1="14.5" x2="28.5" y2="21.5" vector-effect="non-scaling-stroke" />
    <line x1="24" y1="29" x2="24" y2="42" vector-effect="non-scaling-stroke" />
    <!-- Núcleo de decisão IA -->
    <circle
      cx="24"
      cy="24"
      r="5"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      vector-effect="non-scaling-stroke"
    />
    <circle cx="24" cy="24" r="1.8" fill="currentColor" vector-effect="non-scaling-stroke" />
  </svg>
</template>
