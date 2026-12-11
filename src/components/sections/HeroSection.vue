<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue';
import BaseButton from '../common/BaseButton.vue';
import AsciiFingerprintCanvas from '../common/AsciiFingerprintCanvas.vue';

const heroTrackRef = ref<HTMLElement | null>(null);
const scrollProgress = ref(0);
const hasFullyDecoded = ref(false);
const prefersReducedMotion = ref(false);

const activeHash = ref('#0x8F9B2C4E10A7');
const tickerMessage = ref('IA APLICADA // ASSISTENTES E AUTOMAÇÕES COM SAÍDA ESTRUTURADA E TRILHA DE AUDITORIA');

const tickerPool = [
  'IA APLICADA // ASSISTENTES E AUTOMAÇÕES COM SAÍDA ESTRUTURADA E TRILHA DE AUDITORIA',
  'TRATAMENTO DE DADOS // PIPELINES DE LIMPEZA, ANÁLISE E MINIMIZAÇÃO CONFORME A LGPD',
  'APLICATIVOS // DESENVOLVIMENTO ANDROID E WEB DO PROTÓTIPO À PUBLICAÇÃO NA GOOGLE PLAY',
  'P&D AUTORAL // BASALT ID: PESQUISA DE VERIFICAÇÃO DE ATRIBUTOS COM MÍNIMA EXPOSIÇÃO'
];

let tickerInterval: any = null;
let motionQuery: MediaQueryList | null = null;

const TEXT_HEADLINE_PART1 = 'ENGENHARIA DE IA, DADOS E APLICATIVOS';
const TEXT_HEADLINE_PART2 = 'SOLUÇÕES SOB MEDIDA PARA O SEU NEGÓCIO';
const TEXT_HERO_LEAD = 'A GDR AI Solutions desenvolve assistentes e automações com inteligência artificial, pipelines de tratamento de dados, aplicativos Android e web e infraestrutura gerenciada — do protótipo à operação.';

let isScrollTicking = false;

function handleScrollOrResize() {
  if (!isScrollTicking) {
    window.requestAnimationFrame(() => {
      onWindowScroll();
      isScrollTicking = false;
    });
    isScrollTicking = true;
  }
}

function onWindowScroll() {
  if (!heroTrackRef.value) return;
  const rect = heroTrackRef.value.getBoundingClientRect();
  const totalScrollable = rect.height - window.innerHeight;

  if (totalScrollable <= 0) {
    scrollProgress.value = 1;
  } else {
    const scrolled = -rect.top;
    scrollProgress.value = Math.max(0, Math.min(1, scrolled / totalScrollable));
  }

  const prog = scrollProgress.value;

  if (prog >= 0.85) {
    hasFullyDecoded.value = true;
  } else if (prog <= 0.04) {
    hasFullyDecoded.value = false;
  }
}

function skipToDecoded() {
  if (!heroTrackRef.value) return;
  hasFullyDecoded.value = true;
  const targetY = heroTrackRef.value.offsetTop + (heroTrackRef.value.offsetHeight - window.innerHeight);
  window.scrollTo({
    top: targetY,
    behavior: 'smooth'
  });
}

const effectiveAsciiProgress = computed(() => {
  const p = scrollProgress.value;
  if (!hasFullyDecoded.value) {
    return p;
  }
  if (p >= 0.28) return 1.0;
  if (p <= 0.08) return 0.0;
  return (p - 0.08) / 0.20;
});

const asciiOpacity = computed(() => {
  if (prefersReducedMotion.value) return 0;
  const p = scrollProgress.value;
  if (!hasFullyDecoded.value) {
    if (p <= 0.72) return 1;
    if (p >= 0.94) return 0;
    return Math.max(0, 1 - (p - 0.72) / 0.22);
  } else {
    if (p >= 0.28) return 0;
    if (p <= 0.08) return 1;
    return Math.max(0, 1 - (p - 0.08) / 0.20);
  }
});

const heroTextOpacity = computed(() => {
  if (prefersReducedMotion.value || hasFullyDecoded.value) return 1;
  return Math.min(1, Math.max(0, (scrollProgress.value - 0.68) / 0.20));
});

const isHeroContentHidden = computed(() => heroTextOpacity.value <= 0.3);

const isAsciiActive = computed(() => asciiOpacity.value > 0.05);

const activeAsciiTier = ref<'compact' | 'balanced' | 'dense'>('dense');
const activeAsciiGrid = ref({ cols: 70, rows: 46 });

function onAsciiTierChange(tier: 'compact' | 'balanced' | 'dense', cols: number, rows: number) {
  activeAsciiTier.value = tier;
  activeAsciiGrid.value = { cols, rows };
}

const statusPhase = computed(() => {
  const p = effectiveAsciiProgress.value;
  if (activeAsciiTier.value === 'compact') {
    if (p < 0.32) return 'CONTEXTO // LEITURA DE DADOS';
    if (p < 0.62) return 'ARQUITETURA // IA & APPS';
    if (p < 0.86) return 'OPERAÇÃO // DISPERSÃO';
    return 'SISTEMA // GDR AI SOLUTIONS';
  }
  if (p < 0.32) return 'LEITURA DE CONTEXTO // INGESTÃO E ESTRUTURAÇÃO DE DADOS';
  if (p < 0.62) return 'ARQUITETURA DE IA & APPS // MODELAGEM SOB MEDIDA';
  if (p < 0.86) return 'ENTREGA EM PRODUÇÃO // CONFIABILIDADE E OBSERVABILIDADE';
  return 'SISTEMA PRONTO // GDR AI SOLUTIONS';
});

const progressBarVisual = computed(() => {
  const p = effectiveAsciiProgress.value;
  const totalBars = 16;
  const activeBars = Math.round((p / 0.90) * totalBars);
  const filled = Math.min(totalBars, Math.max(0, activeBars));
  return `[${'█'.repeat(filled)}${'.'.repeat(totalBars - filled)}] ${Math.min(100, Math.round(p * 115))}%`;
});

function onMotionPreferenceChange(event: MediaQueryListEvent) {
  prefersReducedMotion.value = event.matches;
  if (event.matches) {
    hasFullyDecoded.value = true;
  }
  handleScrollOrResize();
}

function onHeroKeydown(event: KeyboardEvent) {
  if (event.key === 'Escape' && isAsciiActive.value) {
    skipToDecoded();
  }
}

onMounted(() => {
  motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
  prefersReducedMotion.value = motionQuery.matches;
  if (motionQuery.matches) {
    hasFullyDecoded.value = true;
  }
  motionQuery.addEventListener('change', onMotionPreferenceChange);
  window.addEventListener('scroll', handleScrollOrResize, { passive: true });
  window.addEventListener('resize', handleScrollOrResize, { passive: true });
  window.addEventListener('keydown', onHeroKeydown);

  let poolIdx = 0;
  tickerInterval = setInterval(() => {
    poolIdx = (poolIdx + 1) % tickerPool.length;
    tickerMessage.value = tickerPool[poolIdx];
    activeHash.value = `#0x${Math.random().toString(16).substring(2, 10).toUpperCase()}${Math.random().toString(16).substring(2, 6).toUpperCase()}`;
  }, 4500);

  setTimeout(handleScrollOrResize, 50);
});

onUnmounted(() => {
  clearInterval(tickerInterval);
  window.removeEventListener('scroll', handleScrollOrResize);
  window.removeEventListener('resize', handleScrollOrResize);
  window.removeEventListener('keydown', onHeroKeydown);
  motionQuery?.removeEventListener('change', onMotionPreferenceChange);
});
</script>

<template>
  <div ref="heroTrackRef" class="hero-scroll-track" :class="{ 'reduced-motion': prefersReducedMotion }" id="inicio">
    <div class="sticky-viewport">
      <!-- 1. High-Density ASCII Art Specimen -->
      <div
        class="ascii-layer"
        :style="{ opacity: asciiOpacity, pointerEvents: isAsciiActive ? 'auto' : 'none' }"
        v-show="asciiOpacity > 0.01"
      >
        <AsciiFingerprintCanvas
          :progress="effectiveAsciiProgress"
          :active="isAsciiActive"
          @tier-change="onAsciiTierChange"
        />

        <div class="ascii-hud font-mono">
          <div class="hud-top-tag">
            <span class="hud-pulse"></span>
            <span v-if="activeAsciiTier === 'compact'">GDR AI SOLUTIONS // ENGENHARIA DIGITAL [MOBILE {{ activeAsciiGrid.cols }}×{{ activeAsciiGrid.rows }}]</span>
            <span v-else-if="activeAsciiTier === 'balanced'">GDR AI SOLUTIONS // ENGENHARIA DIGITAL [TABLET {{ activeAsciiGrid.cols }}×{{ activeAsciiGrid.rows }}]</span>
            <span v-else>GDR AI SOLUTIONS // AI · DATA · APPS SPECIMEN [DESKTOP {{ activeAsciiGrid.cols }}×{{ activeAsciiGrid.rows }}]</span>
          </div>

          <div class="hud-bottom-panel">
            <div class="hud-status">
              <span class="status-label">PROCESSO:</span>
              <span class="status-text">{{ statusPhase }}</span>
            </div>
            <div class="hud-metrics">
              <span class="metric-meter">{{ progressBarVisual }}</span>
              <span class="metric-leak">SANTO ANDRÉ · SP // IA, DADOS &amp; APPS</span>
            </div>
            <div class="hud-instructions">
              <div class="scroll-cue">
                <span class="cue-arrow">↓</span>
                <span class="cue-text">ROLE PARA EXPLORAR A GDR AI SOLUTIONS</span>
              </div>
              <button @click="skipToDecoded" class="skip-btn font-mono" title="Pular animação e ver o site imediatamente">
                PULAR INTRO [ESC]
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- 2. Pristine Clean Basalt Background -->
      <div class="clean-basalt-backdrop" aria-hidden="true"></div>

      <!-- 3. Foreground Hero Content -->
      <div
        class="container hero-container"
        :style="{ opacity: heroTextOpacity, pointerEvents: heroTextOpacity > 0.3 ? 'auto' : 'none' }"
        :inert="isHeroContentHidden ? true : undefined"
        :aria-hidden="isHeroContentHidden ? 'true' : undefined"
      >
        <div class="hero-content hero-custom-decode">
          <h1 class="hero-headline">
            <span class="headline-part">{{ TEXT_HEADLINE_PART1 }}</span>
            <span class="headline-emphasis">{{ TEXT_HEADLINE_PART2 }}</span>
          </h1>

          <p class="hero-lead">
            {{ TEXT_HERO_LEAD }}
          </p>

          <div class="hero-ctas">
            <BaseButton href="#showcase" variant="primary" size="lg" scramble text="ABRIR SHOWCASE" />
            <BaseButton href="#contato" variant="secondary" size="lg" scramble text="FALAR CONOSCO" />
          </div>

          <div class="zkp-ticker-box">
            <div class="ticker-head font-mono">
              <span class="ticker-indicator"></span>
              <span class="ticker-title">GDR_STREAM:</span>
              <span class="ticker-hash">{{ activeHash }}</span>
            </div>
            <div class="ticker-body font-mono">
              {{ tickerMessage }}
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.hero-scroll-track {
  position: relative;
  min-height: 250vh;
  background: var(--bg-canvas);
}

.sticky-viewport {
  position: sticky;
  top: 0;
  height: 100vh;
  height: 100svh;
  min-height: 480px;
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  background: radial-gradient(circle at 50% 38%, var(--bg-surface) 0%, var(--bg-canvas) 72%);
}

@supports (height: 100dvh) {
  .sticky-viewport {
    height: 100dvh;
  }
}

.clean-basalt-backdrop {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  background: radial-gradient(circle at 50% 38%, var(--bg-surface) 0%, var(--bg-canvas) 72%);
  z-index: 2;
}

.ascii-layer {
  position: absolute;
  inset: 0;
  z-index: 20;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: opacity 0.25s ease-out;
}

.ascii-hud {
  position: absolute;
  inset: 0;
  pointer-events: none;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: max(88px, calc(env(safe-area-inset-top) + 72px)) max(32px, env(safe-area-inset-right)) max(36px, env(safe-area-inset-bottom)) max(32px, env(safe-area-inset-left));
  z-index: 25;
}

.hud-top-tag {
  align-self: center;
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 11px;
  letter-spacing: 0.16em;
  color: var(--text-secondary);
  background: rgba(11, 15, 18, 0.78);
  padding: 6px 16px;
  border-radius: var(--radius-xs);
  border: 1px solid var(--border-default);
  backdrop-filter: blur(8px);
}

.hud-pulse {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--state-ok);
  box-shadow: 0 0 10px var(--state-ok);
  animation: pulse-glow 2s infinite ease-in-out;
}

@keyframes pulse-glow {
  0%, 100% { opacity: 0.5; transform: scale(0.9); }
  50% { opacity: 1; transform: scale(1.2); }
}

.hud-bottom-panel {
  align-self: center;
  width: 100%;
  max-width: 740px;
  background: rgba(11, 15, 18, 0.88);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-md);
  padding: 16px 22px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  backdrop-filter: blur(14px);
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.6);
  pointer-events: auto;
}

.hud-status {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 12px;
}

.status-label {
  color: var(--brand-on-bg);
  font-weight: 700;
  letter-spacing: 0.08em;
}

.status-text {
  color: var(--text-primary);
  letter-spacing: 0.04em;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.hud-metrics {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 11.5px;
  border-top: 1px solid var(--border-default);
  padding-top: 8px;
}

.metric-meter {
  color: var(--state-ok);
  letter-spacing: 0.12em;
}

.metric-leak {
  color: var(--text-secondary);
  letter-spacing: 0.06em;
}

.hud-instructions {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-top: 4px;
}

.scroll-cue {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 11px;
  color: var(--brand-on-bg);
  letter-spacing: 0.12em;
  animation: cue-drift 2.4s infinite cubic-bezier(0.16, 1, 0.3, 1);
}

@keyframes cue-drift {
  0%, 100% { transform: translateY(0); opacity: 0.75; }
  50% { transform: translateY(4px); opacity: 1; }
}

.skip-btn {
  background: transparent;
  border: 1px solid var(--border-strong);
  color: var(--text-secondary);
  font-size: 10px;
  padding: 10px 12px;
  min-height: 44px;
  border-radius: var(--radius-xs);
  cursor: pointer;
  letter-spacing: 0.1em;
  transition: color 0.2s ease, background-color 0.2s ease, border-color 0.2s ease;
}

.skip-btn:hover {
  background: var(--bg-elevated);
  color: var(--text-primary);
  border-color: var(--brand-on-bg);
}

.hero-container {
  position: relative;
  z-index: 30;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding-top: 40px;
  transition: none;
}

.hero-content {
  max-width: 980px;
  width: 100%;
  min-width: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.hero-headline {
  font-size: clamp(30px, 5.2vw, 70px);
  font-weight: 900;
  line-height: 1.06;
  letter-spacing: -0.035em;
  margin-bottom: var(--space-6);
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
  word-break: break-word;
}

.headline-part {
  color: var(--text-primary);
  display: block;
}

.headline-emphasis {
  color: var(--brand-on-bg);
  display: block;
  text-shadow: 0 0 50px rgba(124, 181, 141, 0.35);
}

.hero-lead {
  font-size: clamp(16px, 1.8vw, 20px);
  color: var(--text-secondary);
  max-width: 740px;
  line-height: 1.6;
  margin-bottom: var(--space-8);
  font-weight: 400;
}

.hero-ctas {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-4);
  flex-wrap: wrap;
  margin-bottom: var(--space-12);
}

.zkp-ticker-box {
  width: 100%;
  max-width: 860px;
  background: rgba(11, 15, 18, 0.85);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-md);
  padding: 10px 18px;
  display: flex;
  align-items: center;
  gap: var(--space-4);
  text-align: left;
  box-shadow: var(--shadow-md);
  backdrop-filter: blur(12px);
}

.ticker-head {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 11px;
  white-space: nowrap;
}

.ticker-indicator {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--state-ok);
  box-shadow: 0 0 8px var(--state-ok);
}

.ticker-title {
  color: var(--text-primary);
  font-weight: 700;
}

.ticker-hash {
  color: var(--brand-on-bg);
}

.ticker-body {
  font-size: 11.5px;
  color: var(--text-secondary);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  flex: 1;
}

@media (max-width: 768px) {
  .hero-scroll-track {
    min-height: 220vh;
  }
  .hero-container {
    padding-top: 60px;
  }
  .hero-content {
    padding: var(--space-5);
    border-radius: var(--radius-lg);
    background-color: rgba(7, 10, 12, 0.88);
  }
  .ascii-hud {
    padding: max(72px, calc(env(safe-area-inset-top) + 60px)) max(16px, env(safe-area-inset-right)) max(20px, env(safe-area-inset-bottom)) max(16px, env(safe-area-inset-left));
  }
  .hud-bottom-panel {
    padding: 12px 14px;
  }
  .hud-status {
    font-size: 11px;
  }
  .hud-metrics {
    flex-direction: column;
    align-items: flex-start;
    gap: 4px;
  }
  .zkp-ticker-box {
    flex-direction: column;
    align-items: flex-start;
    gap: 6px;
  }
}

@media (max-width: 540px) {
  .hero-scroll-track {
    min-height: 210vh;
  }
  .ascii-hud {
    padding: max(64px, calc(env(safe-area-inset-top) + 54px)) max(10px, env(safe-area-inset-right)) max(14px, env(safe-area-inset-bottom)) max(10px, env(safe-area-inset-left));
  }
  .hero-headline {
    font-size: clamp(26px, 8.2vw, 36px);
    overflow-wrap: anywhere;
  }
  .hero-lead {
    font-size: 15px;
  }
  .hero-ctas {
    width: 100%;
    flex-direction: column;
    gap: var(--space-3);
  }
  .hero-ctas :deep(.btn-kinetic) {
    width: 100%;
  }
  .hud-top-tag {
    font-size: 9px;
    letter-spacing: 0.08em;
    padding: 4px 10px;
    max-width: 96%;
    text-overflow: ellipsis;
    overflow: hidden;
    white-space: nowrap;
  }
  .hud-bottom-panel {
    padding: 10px 12px;
    gap: 6px;
    max-width: 96%;
  }
  .hud-status {
    font-size: 10px;
  }
  .status-label,
  .status-text {
    font-size: 9.5px;
  }
  .hud-metrics {
    font-size: 10px;
    padding-top: 6px;
  }
  .scroll-cue {
    font-size: 9.5px;
  }
  .skip-btn {
    font-size: 9.5px;
    padding: 8px 10px;
    min-height: 44px;
  }
}

@media (max-height: 620px) {
  .hero-scroll-track {
    min-height: 185svh;
  }
  .sticky-viewport {
    min-height: 320px;
  }

  .ascii-hud {
    padding-top: max(58px, calc(env(safe-area-inset-top) + 50px));
    padding-bottom: max(8px, env(safe-area-inset-bottom));
  }

  .hud-bottom-panel {
    padding: 8px 12px;
    gap: 4px;
  }

  .hud-metrics,
  .status-label {
    display: none;
  }

  .hero-container {
    padding-top: 68px;
  }

  .hero-content {
    width: min(92%, 760px);
    padding: var(--space-3) var(--space-5);
    border-radius: var(--radius-md);
    background-color: rgba(7, 10, 12, 0.9);
  }

  .hero-headline {
    font-size: clamp(24px, 5.5vw, 42px);
    margin-bottom: var(--space-2);
    gap: var(--space-1);
  }

  .hero-lead {
    font-size: 14px;
    line-height: 1.35;
    margin-bottom: var(--space-3);
  }

  .hero-ctas {
    margin-bottom: 0;
  }

  .zkp-ticker-box {
    display: none;
  }
}

@media (prefers-reduced-motion: reduce) {
  .hero-scroll-track,
  .hero-scroll-track.reduced-motion {
    min-height: 100svh;
  }

  .sticky-viewport {
    position: relative;
  }

  .ascii-layer {
    display: none;
  }

  .hero-container {
    opacity: 1 !important;
    transition: none;
  }
}
</style>
