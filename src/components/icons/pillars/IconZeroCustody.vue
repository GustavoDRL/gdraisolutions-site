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
    <!-- Escudo Monolítico Basáltico -->
    <path
      d="M24 5 L39 11.5 V24 C39 34 24 43 24 43 C24 43 9 34 9 24 V11.5 Z"
      vector-effect="non-scaling-stroke"
    />

    <!-- Crista Topológica / Faceta Central -->
    <line
      x1="24"
      y1="5"
      x2="24"
      y2="20"
      vector-effect="non-scaling-stroke"
    />

    <!-- Núcleo de Vazio Soberano (Zero Bytes Retidos) -->
    <circle
      cx="24"
      cy="26"
      r="4"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      vector-effect="non-scaling-stroke"
    />
    <circle
      cx="24"
      cy="26"
      r="1.5"
      fill="currentColor"
      vector-effect="non-scaling-stroke"
    />

    <!-- Fenda de Dissipação Inferior -->
    <line
      x1="24"
      y1="30"
      x2="24"
      y2="41"
      opacity="0.4"
      vector-effect="non-scaling-stroke"
    />
  </svg>
</template>
