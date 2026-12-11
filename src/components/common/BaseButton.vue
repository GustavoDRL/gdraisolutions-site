<script setup lang="ts">
import { ref } from 'vue';

interface Props {
  variant?: 'primary' | 'secondary' | 'outline' | 'terminal';
  size?: 'sm' | 'md' | 'lg';
  loading?: boolean;
  disabled?: boolean;
  type?: 'button' | 'submit' | 'reset';
  scramble?: boolean;
  text?: string;
  prefixCode?: string;
  href?: string;
}

const props = withDefaults(defineProps<Props>(), {
  variant: 'primary',
  size: 'md',
  loading: false,
  disabled: false,
  type: 'button',
  scramble: false,
  text: '',
  prefixCode: '',
  href: undefined
});

const displayText = ref(props.text);
const isHovered = ref(false);
let interval: any = null;

const glyphs = '01#%*+<>_[]/';

function onMouseEnter() {
  isHovered.value = true;
  if (!props.scramble || !props.text) return;

  const original = props.text;
  let iteration = 0;
  clearInterval(interval);

  interval = setInterval(() => {
    displayText.value = original
      .split('')
      .map((char, index) => {
        if (char === ' ') return ' ';
        if (index < iteration) return original[index];
        return glyphs[Math.floor(Math.random() * glyphs.length)];
      })
      .join('');

    if (iteration >= original.length) {
      clearInterval(interval);
      displayText.value = original;
    }
    iteration += 1 / 2;
  }, 25);
}

function onMouseLeave() {
  isHovered.value = false;
  clearInterval(interval);
  if (props.text) displayText.value = props.text;
}
</script>

<template>
  <component
    :is="href ? 'a' : 'button'"
    :href="href"
    :type="href ? undefined : type"
    class="btn-kinetic"
    :class="[`variant-${variant}`, `size-${size}`, { 'is-loading': loading }]"
    :disabled="href ? undefined : disabled || loading"
    :aria-disabled="href && (disabled || loading) ? 'true' : undefined"
    @mouseenter="onMouseEnter"
    @mouseleave="onMouseLeave"
  >
    <span v-if="prefixCode" class="btn-prefix font-mono">{{ prefixCode }}</span>
    <span v-if="loading" class="btn-spinner" aria-hidden="true"></span>
    <span class="btn-label font-mono">
      <slot>{{ displayText || text }}</slot>
    </span>
    <slot name="suffix"></slot>
  </component>
</template>

<style scoped>
.btn-kinetic {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-2);
  border-radius: var(--radius-md);
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  transition: color var(--transition-normal), background-color var(--transition-normal), border-color var(--transition-normal), box-shadow var(--transition-normal), opacity var(--transition-normal);
  white-space: nowrap;
  user-select: none;
  position: relative;
  overflow: hidden;
}

/* Sizes */
.size-sm {
  font-size: 11px;
  padding: 8px 16px;
  min-height: 44px;
}

.size-md {
  font-size: 13px;
  padding: 12px 24px;
  height: 44px;
}

.size-lg {
  font-size: 14px;
  padding: 16px 32px;
  height: 52px;
}

/* Variants */
.variant-primary {
  background: var(--brand-fill);
  color: var(--brand-fill-ink);
  border: 1px solid var(--brand-on-bg);
  box-shadow: 0 4px 14px var(--brand-focus);
}

.variant-primary:hover:not(:disabled) {
  background: var(--brand-fill-hover);
  box-shadow: 0 6px 20px rgba(124, 181, 141, 0.45);
  transform: translateY(-1px);
}

.variant-secondary {
  background: var(--bg-elevated);
  color: var(--text-primary);
  border: 1px solid var(--border-strong);
}

.variant-secondary:hover:not(:disabled) {
  border-color: var(--brand-on-bg);
  color: var(--brand-on-bg);
  background: var(--bg-surface);
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.4);
  transform: translateY(-1px);
}

.variant-outline {
  background: transparent;
  color: var(--text-secondary);
  border: 1px solid var(--border-strong);
}

.variant-outline:hover:not(:disabled) {
  border-color: var(--brand-on-bg);
  color: var(--text-primary);
  background: rgba(124, 181, 141, 0.08);
}

.variant-terminal {
  background: var(--bg-sunken);
  color: var(--state-ok);
  border: 1px solid var(--border-strong);
}

.variant-terminal:hover:not(:disabled) {
  border-color: var(--state-ok);
  box-shadow: 0 0 16px var(--brand-focus);
  color: var(--text-primary);
}

.btn-prefix {
  color: var(--text-secondary);
  font-size: 0.9em;
  opacity: 0.8;
}

.btn-kinetic:disabled {
  opacity: 0.45;
  cursor: not-allowed;
  transform: none !important;
}

.btn-spinner {
  width: 14px;
  height: 14px;
  border: 2px solid rgba(255, 255, 255, 0.25);
  border-top-color: currentColor;
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}
</style>
