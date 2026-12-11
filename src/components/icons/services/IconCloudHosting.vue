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
    <!-- Racks / nós de hospedagem gerenciada -->
    <rect x="8" y="8" width="32" height="10" rx="2.5" vector-effect="non-scaling-stroke" />
    <rect x="8" y="21" width="32" height="10" rx="2.5" vector-effect="non-scaling-stroke" />
    <line x1="14" y1="31" x2="14" y2="39" vector-effect="non-scaling-stroke" />
    <line x1="34" y1="31" x2="34" y2="39" vector-effect="non-scaling-stroke" />
    <line x1="10" y1="39" x2="38" y2="39" vector-effect="non-scaling-stroke" />
    <!-- Indicadores de saúde ativos -->
    <circle
      cx="14"
      cy="13"
      r="1.8"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      fill="currentColor"
      vector-effect="non-scaling-stroke"
    />
    <circle
      cx="14"
      cy="26"
      r="1.8"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      fill="currentColor"
      vector-effect="non-scaling-stroke"
    />
    <line x1="22" y1="13" x2="34" y2="13" vector-effect="non-scaling-stroke" />
    <line x1="22" y1="26" x2="34" y2="26" vector-effect="non-scaling-stroke" />
  </svg>
</template>
