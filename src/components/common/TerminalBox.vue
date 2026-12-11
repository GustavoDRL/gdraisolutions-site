<script setup lang="ts">
import { ref } from 'vue';

interface Props {
  title?: string;
  copyable?: boolean;
  copyText?: string;
  badge?: string;
}

const props = withDefaults(defineProps<Props>(), {
  title: 'gdr-ai // runtime',
  copyable: false,
  copyText: '',
  badge: ''
});

const copied = ref(false);

async function copyToClipboard() {
  if (!props.copyText) return;
  try {
    await navigator.clipboard.writeText(props.copyText);
    copied.value = true;
    setTimeout(() => { copied.value = false; }, 2000);
  } catch (err) {
    console.error('Failed to copy', err);
  }
}
</script>

<template>
  <div class="terminal-box">
    <div class="term-header">
      <div class="term-controls">
        <span class="term-dot dot-close"></span>
        <span class="term-dot dot-minimize"></span>
        <span class="term-dot dot-expand"></span>
      </div>

      <div class="term-title font-mono">
        {{ title }}
      </div>

      <div class="term-actions">
        <span v-if="badge" class="term-badge font-mono">{{ badge }}</span>
        <button
          v-if="copyable"
          class="term-copy-btn font-mono"
          :class="{ copied }"
          @click="copyToClipboard"
          title="Copiar código"
        >
          {{ copied ? 'COPIADO' : 'COPIAR' }}
        </button>
      </div>
    </div>

    <div class="term-content font-mono">
      <slot></slot>
    </div>
  </div>
</template>

<style scoped>
.terminal-box {
  background: var(--bg-sunken);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-lg);
  overflow: hidden;
  box-shadow: var(--shadow-lg);
  display: flex;
  flex-direction: column;
}

.term-header {
  background: var(--bg-sunken);
  border-bottom: 1px solid var(--border-default);
  padding: 10px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-4);
  user-select: none;
}

.term-controls {
  display: flex;
  align-items: center;
  gap: 6px;
}

.term-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  opacity: 0.8;
}

.dot-close { background-color: var(--state-danger-border); }
.dot-minimize { background-color: var(--state-warn); }
.dot-expand { background-color: var(--state-ok); }

.term-title {
  font-size: 11.5px;
  color: var(--text-secondary);
  letter-spacing: 0.05em;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.term-actions {
  display: flex;
  align-items: center;
  gap: var(--space-2);
}

.term-badge {
  font-size: 10px;
  color: var(--brand-on-bg);
  background: rgba(124, 181, 141, 0.15);
  border: 1px solid rgba(124, 181, 141, 0.3);
  padding: 2px 8px;
  border-radius: var(--radius-xs);
}

.term-copy-btn {
  font-size: 10px;
  padding: 9px 10px;
  min-height: 44px;
  border-radius: var(--radius-xs);
  border: 1px solid var(--border-default);
  color: var(--text-secondary);
  transition: color var(--transition-fast), border-color var(--transition-fast), background-color var(--transition-fast);
}

.term-copy-btn:hover {
  color: var(--brand-on-bg);
  border-color: var(--brand-on-bg);
}

.term-copy-btn.copied {
  color: var(--state-ok);
  border-color: var(--state-ok);
}

.term-content {
  padding: var(--space-4);
  font-size: 12.5px;
  line-height: 1.6;
  color: var(--text-primary);
  overflow-x: auto;
}
</style>
