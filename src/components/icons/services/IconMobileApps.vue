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
    <!-- Moldura do dispositivo móvel / WebView -->
    <rect x="13" y="6" width="22" height="36" rx="4" vector-effect="non-scaling-stroke" />
    <line x1="21" y1="10.5" x2="27" y2="10.5" vector-effect="non-scaling-stroke" />
    <!-- Módulo ativo de aplicação -->
    <rect
      x="18"
      y="16"
      width="12"
      height="14"
      rx="2"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      vector-effect="non-scaling-stroke"
    />
    <polyline
      points="21,23 23.2,25.5 27.5,20.5"
      :stroke="accent ? 'var(--brand-on-bg, #9ACBA8)' : 'currentColor'"
      vector-effect="non-scaling-stroke"
    />
    <circle cx="24" cy="36.5" r="1.4" fill="currentColor" vector-effect="non-scaling-stroke" />
  </svg>
</template>
