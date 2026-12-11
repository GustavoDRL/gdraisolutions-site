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
    <!-- Pacote do Chip Físico Octogonal Chanfrado (Estilo Basáltico) -->
    <path
      d="M16 8 H32 L40 16 V32 L32 40 H16 L8 32 V16 Z"
      vector-effect="non-scaling-stroke"
    />

    <!-- Barramentos Cardeais de Hardware (Norte, Sul, Leste, Oeste) -->
    <line x1="24" y1="3.5" x2="24" y2="8" vector-effect="non-scaling-stroke" />
    <line x1="24" y1="40" x2="24" y2="44.5" vector-effect="non-scaling-stroke" />
    <line x1="3.5" y1="24" x2="8" y2="24" vector-effect="non-scaling-stroke" />
    <line x1="40" y1="24" x2="44.5" y2="24" vector-effect="non-scaling-stroke" />

    <!-- Chave Criptográfica no Núcleo do Silício -->
    <circle
      cx="24"
      cy="20"
      r="3.5"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      vector-effect="non-scaling-stroke"
    />
    <line
      x1="24"
      y1="23.5"
      x2="24"
      y2="32.5"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      vector-effect="non-scaling-stroke"
    />
    <line
      x1="24"
      y1="29.5"
      x2="28"
      y2="29.5"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      vector-effect="non-scaling-stroke"
    />
  </svg>
</template>
