<script setup lang="ts">
import { ref } from 'vue';
import BrandLogo from '../common/BrandLogo.vue';
import BaseButton from '../common/BaseButton.vue';

const crtActive = ref(true);

function toggleCrt() {
  crtActive.value = !crtActive.value;
  if (crtActive.value) {
    document.body.classList.add('crt-overlay');
  } else {
    document.body.classList.remove('crt-overlay');
  }
}
</script>

<template>
  <header class="app-header">
    <div class="header-container">
      <div class="header-left">
        <a href="#inicio" class="brand-link" aria-label="GDR AI Solutions — início">
          <BrandLogo class="header-logo-full" size="md" theme="dark" />
          <BrandLogo class="header-logo-compact" variant="symbol-only" size="md" theme="dark" />
        </a>
      </div>

      <nav class="header-nav font-mono" aria-label="Navegação principal">
        <a href="#servicos" class="nav-link">SERVIÇOS</a>
        <a href="#showcase" class="nav-link">SHOWCASE</a>
        <a href="#diferenciais" class="nav-link">DIFERENCIAIS</a>
        <a href="#arquitetura" class="nav-link">ARQUITETURA</a>
      </nav>

      <div class="header-actions">
        <button
          class="crt-toggle-btn font-mono"
          :class="{ active: crtActive }"
          @click="toggleCrt"
          :aria-pressed="crtActive"
          title="Alternar efeito scanline CRT"
        >
          CRT: {{ crtActive ? 'ON' : 'OFF' }}
        </button>

        <BaseButton href="#contato" variant="primary" size="sm">
          FALAR CONOSCO
        </BaseButton>
      </div>
    </div>
  </header>
</template>

<style scoped>
.app-header {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  z-index: 1000;
  background: rgba(11, 15, 18, 0.88);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--border-default);
  height: 68px;
  display: flex;
  align-items: center;
}

.header-container {
  width: 100%;
  max-width: 1280px;
  margin: 0 auto;
  padding: 0 var(--space-8);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-6);
}

.header-left {
  display: flex;
  align-items: center;
}

.brand-link {
  display: flex;
  align-items: center;
  transition: opacity var(--transition-fast);
  min-height: 44px;
}

.brand-link:hover {
  opacity: 0.9;
}

.header-logo-compact {
  display: none;
}

.header-nav {
  display: flex;
  align-items: center;
  gap: var(--space-8);
}

.nav-link {
  font-size: 12px;
  font-weight: 500;
  color: var(--text-secondary);
  letter-spacing: 0.1em;
  padding: 12px 4px;
  min-height: 44px;
  transition: color var(--transition-fast);
  position: relative;
}

.nav-link:hover {
  color: var(--brand-on-bg);
}

.nav-link:hover::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;
  height: 1px;
  background: var(--brand-fill);
  box-shadow: 0 0 6px var(--brand-focus);
}

.header-actions {
  display: flex;
  align-items: center;
  gap: var(--space-4);
}

.crt-toggle-btn {
  font-size: 11px;
  color: var(--text-secondary);
  padding: 9px 12px;
  min-height: 44px;
  border-radius: var(--radius-md);
  border: 1px solid var(--border-default);
  background: rgba(16, 20, 26, 0.6);
  transition: color var(--transition-fast), border-color var(--transition-fast), background-color var(--transition-fast);
  letter-spacing: 0.06em;
  cursor: pointer;
}

.crt-toggle-btn:hover {
  border-color: var(--border-strong);
  color: var(--text-primary);
}

.crt-toggle-btn.active {
  color: var(--brand-on-bg);
  border-color: rgba(124, 181, 141, 0.4);
  background: rgba(124, 181, 141, 0.08);
}

@media (max-width: 960px) {
  .header-nav {
    display: none;
  }
}

@media (max-width: 640px) {
  .header-container {
    padding-inline: var(--space-4);
    gap: var(--space-3);
  }

  .crt-toggle-btn {
    display: none;
  }

  .header-logo-full {
    display: none;
  }

  .header-logo-compact {
    display: inline-flex;
  }
}
</style>
