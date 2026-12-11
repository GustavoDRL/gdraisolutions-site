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
    <!-- Régua Rígida de Teto Financeiro (Limite Máximo) -->
    <line x1="8" y1="10" x2="40" y2="10" vector-effect="non-scaling-stroke" />
    <line x1="8" y1="7" x2="8" y2="13" vector-effect="non-scaling-stroke" />
    <line x1="40" y1="7" x2="40" y2="13" vector-effect="non-scaling-stroke" />

    <!-- Ciclo Recorrente de Mandato -->
    <path
      d="M36 26 C36 32.8 30.6 38.5 24 38.5 C17.4 38.5 12 32.8 12 26 C12 19.8 16.6 14.6 22.8 13.7"
      vector-effect="non-scaling-stroke"
    />
    <!-- Seta do Fluxo de Autorização -->
    <polyline
      points="20 9.5 23.5 13.5 19.5 17"
      vector-effect="non-scaling-stroke"
    />

    <!-- Trava / Pino Central de Limite de Gastos -->
    <line
      x1="24"
      y1="21"
      x2="24"
      y2="31"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      vector-effect="non-scaling-stroke"
    />

    <!-- Ponto de Revogação Imediata -->
    <circle
      cx="36"
      cy="26"
      r="2"
      fill="currentColor"
      vector-effect="non-scaling-stroke"
    />
  </svg>
</template>
