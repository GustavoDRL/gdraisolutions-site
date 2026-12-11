<script setup lang="ts">
interface Props {
  variant?: 'verified' | 'zkp' | 'active' | 'warning' | 'muted' | 'danger';
  pulse?: boolean;
}

withDefaults(defineProps<Props>(), {
  variant: 'zkp',
  pulse: false
});
</script>

<template>
  <span class="base-badge font-mono" :class="[`variant-${variant}`]">
    <span v-if="pulse" class="badge-dot" aria-hidden="true"></span>
    <slot></slot>
  </span>
</template>

<style scoped>
.base-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px;
  border-radius: var(--radius-pill);
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  user-select: none;
  width: fit-content;
}

.variant-zkp {
  background: rgba(124, 181, 141, 0.12);
  color: var(--brand-on-bg);
  border: 1px solid rgba(124, 181, 141, 0.35);
}

.variant-verified {
  background: rgba(154, 203, 168, 0.12);
  color: var(--state-ok);
  border: 1px solid rgba(154, 203, 168, 0.35);
}

.variant-active {
  background: rgba(54, 67, 79, 0.3);
  color: var(--text-primary);
  border: 1px solid var(--border-strong);
}

.variant-warning {
  background: rgba(194, 162, 119, 0.12);
  color: var(--state-warn);
  border: 1px solid rgba(194, 162, 119, 0.35);
}

.variant-danger {
  background: rgba(168, 66, 50, 0.12);
  color: var(--state-danger);
  border: 1px solid rgba(168, 66, 50, 0.35);
}

.variant-muted {
  background: rgba(22, 28, 36, 0.8);
  color: var(--text-secondary);
  border: 1px solid var(--border-default);
}

.badge-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background-color: currentColor;
  box-shadow: 0 0 8px currentColor;
  animation: pulse 1.8s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.3; transform: scale(0.85); }
}
</style>
