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
    <!-- Camadas estratificadas de pipeline de dados -->
    <polygon
      points="24,7 40,14 24,21 8,14"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      vector-effect="non-scaling-stroke"
    />
    <path d="M8 24 L24 31 L40 24" vector-effect="non-scaling-stroke" />
    <path d="M8 33 L24 40 L40 33" vector-effect="non-scaling-stroke" />
    <line x1="24" y1="21" x2="24" y2="40" opacity="0.45" vector-effect="non-scaling-stroke" />
  </svg>
</template>
