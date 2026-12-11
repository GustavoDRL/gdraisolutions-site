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
    <!-- Prisma Superior: Identidade Virtual Efêmera -->
    <polygon
      points="24,6 38,13.5 24,21 10,13.5"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      vector-effect="non-scaling-stroke"
    />
    <!-- Nó de Identidade Virtual -->
    <circle
      cx="24"
      cy="13.5"
      r="2"
      fill="currentColor"
      vector-effect="non-scaling-stroke"
    />

    <!-- Monólito Inferior Escalonado: Identidade Real Soberana -->
    <!-- Topo da Base -->
    <path
      d="M10 24.5 L24 32 L38 24.5"
      vector-effect="non-scaling-stroke"
    />
    <!-- Parede Chanfrada da Base -->
    <path
      d="M10 24.5 V33.5 L24 41 L38 33.5 V24.5"
      vector-effect="non-scaling-stroke"
    />
    <!-- Aresta Central Basáltica -->
    <line
      x1="24"
      y1="32"
      x2="24"
      y2="41"
      vector-effect="non-scaling-stroke"
    />
  </svg>
</template>
