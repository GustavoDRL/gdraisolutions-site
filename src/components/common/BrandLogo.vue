<script setup lang="ts">
import { computed } from 'vue';

interface Props {
  variant?: 'horizontal' | 'symbol-only' | 'vertical';
  size?: 'sm' | 'md' | 'lg';
  theme?: 'dark' | 'light';
  showTagline?: boolean;
}

const props = withDefaults(defineProps<Props>(), {
  variant: 'horizontal',
  size: 'md',
  theme: 'dark',
  showTagline: true
});

const heightMap = {
  sm: 28,
  md: 44,
  lg: 52
};

const height = computed(() => heightMap[props.size] || 40);

const arquivoBase = computed(() => {
  if (props.variant === 'symbol-only') return 'simbolo-reduzido';
  if (props.variant === 'vertical') return 'lockup-vertical';
  return 'lockup-horizontal';
});

const sufixoTema = computed(() => (props.theme === 'light' ? 'claro' : 'escuro'));

const src = computed(
  () => `${import.meta.env.BASE_URL}marca/${arquivoBase.value}-${sufixoTema.value}.svg`
);
</script>

<template>
  <div class="brand-logo" :class="[`size-${size}`, `variant-${variant}`]">
    <img :src="src" :height="height" alt="GDR AI Solutions" class="logo-mark" />

    <span v-if="variant !== 'symbol-only' && showTagline" class="brand-tagline font-mono">
      AI // DATA // APPS
    </span>
  </div>
</template>

<style scoped>
.brand-logo {
  display: inline-flex;
  align-items: center;
  gap: var(--space-3);
  text-decoration: none;
  user-select: none;
}

.variant-vertical {
  flex-direction: column;
  text-align: center;
  gap: var(--space-2);
}

.logo-mark {
  width: auto;
  flex-shrink: 0;
  min-width: 44px;
  min-height: 44px;
  transition: transform var(--transition-normal), filter var(--transition-normal);
  filter: drop-shadow(0 0 12px color-mix(in srgb, var(--state-ok) 15%, transparent));
}

.brand-logo:hover .logo-mark {
  transform: scale(1.05);
  filter: drop-shadow(0 0 18px color-mix(in srgb, var(--state-ok) 35%, transparent));
}

.brand-tagline {
  font-size: 8.5px;
  letter-spacing: 0.22em;
  color: var(--text-secondary);
  margin-top: 5px;
}
</style>
