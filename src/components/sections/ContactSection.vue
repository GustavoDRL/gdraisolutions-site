<script setup lang="ts">
import { ref, computed, watch, onMounted } from 'vue';
import BaseButton from '../common/BaseButton.vue';
import {
  CONTACT_EMAIL,
  ContactBriefing,
  ContactTrack,
  buildContactBriefing,
  buildMailtoUrl
} from '../../services/showcase';

const trackType = ref<ContactTrack>('b2b_project');
const trackOrder: readonly ContactTrack[] = ['b2b_project', 'b2c_support'];

function onTrackKeydown(event: KeyboardEvent) {
  if (!['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Home', 'End'].includes(event.key)) return;
  event.preventDefault();
  const current = trackOrder.indexOf(trackType.value);
  const forward = event.key === 'ArrowRight' || event.key === 'ArrowDown';
  const next = event.key === 'Home' ? 0 : event.key === 'End' ? trackOrder.length - 1 :
    (current + (forward ? 1 : -1) + trackOrder.length) % trackOrder.length;
  trackType.value = trackOrder[next];
  document.getElementById(trackOrder[next] === 'b2b_project' ? 'tab-b2b' : 'tab-b2c')?.focus();
}

const name = ref('');
const email = ref('');
const company = ref('');
const serviceInterest = ref('Soluções com IA');
const supportTopic = ref('Suporte a aplicativo');
const userNotes = ref('');

const emailTouched = ref(false);
const isEmailValid = computed(() => {
  if (!email.value) return true;
  return /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email.value.trim());
});

const liveHashDigest = ref('0x0000000000000000000000000000000000000000000000000000000000000000');

async function recalculateLocalHash() {
  const isB2B = trackType.value === 'b2b_project';
  const contextPart = isB2B ? `${company.value.trim()}:${serviceInterest.value}` : supportTopic.value;
  const seed = `${name.value.trim()}:${email.value.trim()}:${contextPart}:${userNotes.value.trim()}:${trackType.value}`;

  if (!name.value.trim() && !email.value.trim() && !company.value.trim() && !userNotes.value.trim()) {
    liveHashDigest.value = '0x0000000000000000000000000000000000000000000000000000000000000000';
    return;
  }
  try {
    const encoder = new TextEncoder();
    const hashBuffer = await crypto.subtle.digest('SHA-256', encoder.encode(seed));
    const hashArray = Array.from(new Uint8Array(hashBuffer));
    liveHashDigest.value = '0x' + hashArray.map(b => b.toString(16).padStart(2, '0')).join('');
  } catch {
    let h = 0;
    for (let i = 0; i < seed.length; i++) {
      h = ((h << 5) - h) + seed.charCodeAt(i);
      h |= 0;
    }
    liveHashDigest.value = '0x' + Math.abs(h).toString(16).padStart(64, '0');
  }
}

watch([name, email, company, serviceInterest, supportTopic, userNotes, trackType], () => {
  recalculateLocalHash();
});

onMounted(() => {
  recalculateLocalHash();
});

const briefingCompleteness = computed(() => {
  const isB2B = trackType.value === 'b2b_project';
  let total = 0;
  const n = name.value.trim();
  const e = email.value.trim();
  const c = company.value.trim();
  const notes = userNotes.value.trim();

  if (isB2B) {
    total += Math.min(25, Math.round(n.length * 2.5));
    total += Math.min(20, Math.round(e.length * 1.5));
    if (e.length > 5 && isEmailValid.value) total += 15;
    total += Math.min(20, Math.round(c.length * 2.0));
    total += Math.min(20, Math.round(notes.length * 1.0));
  } else {
    total += Math.min(30, Math.round(n.length * 3.0));
    total += Math.min(25, Math.round(e.length * 2.0));
    if (e.length > 5 && isEmailValid.value) total += 20;
    total += Math.min(25, Math.round(notes.length * 1.2));
  }

  return Math.min(100, Math.max(0, total));
});

const previewProtocol = computed(() => {
  const slice = liveHashDigest.value.replace(/^0x/, '').slice(0, 8).toUpperCase();
  return slice === '00000000' ? 'GDR-PENDENTE' : `GDR-${slice}`;
});

const generatedBriefing = ref<ContactBriefing | null>(null);
const errorMessage = ref('');
const copiedField = ref<string | null>(null);

const mailtoUrl = computed(() => (generatedBriefing.value ? buildMailtoUrl(generatedBriefing.value) : ''));

async function copyToClipboard(text: string, identifier: string) {
  try {
    await navigator.clipboard.writeText(text);
    copiedField.value = identifier;
    setTimeout(() => {
      if (copiedField.value === identifier) copiedField.value = null;
    }, 2400);
  } catch (err) {
    console.error('Falha ao copiar:', err);
  }
}

function downloadJsonBriefing() {
  if (!generatedBriefing.value) return;
  const blob = new Blob([JSON.stringify(generatedBriefing.value.summary, null, 2)], {
    type: 'application/json;charset=utf-8'
  });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement('a');
  anchor.href = url;
  anchor.download = `gdr-briefing-${generatedBriefing.value.protocol.toLowerCase()}.json`;
  document.body.appendChild(anchor);
  anchor.click();
  document.body.removeChild(anchor);
  URL.revokeObjectURL(url);
}

function submitBriefing() {
  emailTouched.value = true;
  if (!name.value.trim() || !email.value.trim()) {
    errorMessage.value = 'Informe seu nome e e-mail para gerar o briefing estruturado.';
    return;
  }

  if (!isEmailValid.value) {
    errorMessage.value = 'Formato de e-mail inválido. Verifique e tente novamente.';
    return;
  }

  errorMessage.value = '';
  generatedBriefing.value = buildContactBriefing({
    track: trackType.value,
    name: name.value,
    email: email.value,
    company: company.value,
    serviceInterest: serviceInterest.value,
    supportTopic: supportTopic.value,
    notes: userNotes.value,
    protocolHash: liveHashDigest.value
  });
}

function resetForm() {
  generatedBriefing.value = null;
  name.value = '';
  email.value = '';
  company.value = '';
  userNotes.value = '';
  errorMessage.value = '';
  emailTouched.value = false;
  recalculateLocalHash();
}
</script>

<template>
  <section id="contato" class="waitlist-section" aria-label="Contato GDR AI Solutions">
    <div class="container">
      <div class="section-intro text-center">
        <h2 class="section-title decode-on-scroll">
          Fale com a GDR AI Solutions
        </h2>
        <p class="section-subtitle decode-on-scroll">
          Prepare seu briefing localmente no navegador e envie diretamente para nossa equipe, ou fale por e-mail em
          <a class="direct-email-link" :href="`mailto:${CONTACT_EMAIL}`">{{ CONTACT_EMAIL }}</a>.
        </p>
      </div>

      <div class="genesis-card">
        <div class="mode-tabs" role="tablist" aria-label="Modalidade de contato" @keydown="onTrackKeydown">
          <button
            id="tab-b2b"
            type="button"
            role="tab"
            :aria-selected="trackType === 'b2b_project'"
            :tabindex="trackType === 'b2b_project' ? 0 : -1"
            aria-controls="credential-panel"
            class="mode-tab-btn font-mono"
            :class="{ active: trackType === 'b2b_project' }"
            @click="trackType = 'b2b_project'"
          >
            <svg class="tab-svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect>
              <path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path>
            </svg>
            <div class="tab-content-text">
              <span class="tab-title">PROJETO / EMPRESA</span>
              <span class="tab-sub">IA, Dados, Aplicativos e Hospedagem</span>
            </div>
            <span v-if="trackType === 'b2b_project'" class="active-dot" aria-hidden="true"></span>
          </button>

          <button
            id="tab-b2c"
            type="button"
            role="tab"
            :aria-selected="trackType === 'b2c_support'"
            :tabindex="trackType === 'b2c_support' ? 0 : -1"
            aria-controls="credential-panel"
            class="mode-tab-btn font-mono"
            :class="{ active: trackType === 'b2c_support' }"
            @click="trackType = 'b2c_support'"
          >
            <svg class="tab-svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path>
              <path d="m9 12 2 2 4-4"></path>
            </svg>
            <div class="tab-content-text">
              <span class="tab-title">APPS &amp; SUPORTE</span>
              <span class="tab-sub">Usuários, Google Play e LGPD</span>
            </div>
            <span v-if="trackType === 'b2c_support'" class="active-dot" aria-hidden="true"></span>
          </button>
        </div>

        <div
          id="credential-panel"
          class="genesis-grid"
          role="tabpanel"
          :aria-labelledby="trackType === 'b2b_project' ? 'tab-b2b' : 'tab-b2c'"
        >
          <!-- Left Column -->
          <div class="genesis-left">
            <div class="left-main-stack">
              <div class="track-header">
                <h3 class="track-heading">
                  {{ trackType === 'b2b_project'
                    ? 'Estruture sua demanda com clareza técnica'
                    : 'Atendimento direto para usuários e titulares' }}
                </h3>

                <div class="track-tag font-mono">
                  <span class="status-indicator" aria-hidden="true"></span>
                  <span>{{ trackType === 'b2b_project' ? 'CANAL DE PROJETOS · SANTO ANDRÉ, SP' : 'SUPORTE & PRIVACIDADE (LGPD)' }}</span>
                </div>

                <p class="track-desc">
                  {{ trackType === 'b2b_project'
                    ? 'Descreva o contexto da sua empresa para avaliarmos arquitetura, prazo e entrega — seja um assistente com IA, tratamento de dados, aplicativo ou hospedagem.'
                    : 'Precisa de suporte para algum aplicativo publicado pela GDR AI Solutions ou deseja exercer direitos da LGPD? Monte a mensagem e envie direto ao encarregado.' }}
                </p>
              </div>

              <div class="track-checklist">
                <div class="check-item">
                  <div class="check-badge" aria-hidden="true">
                    <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
                      <polyline points="20 6 9 17 4 12"></polyline>
                    </svg>
                  </div>
                  <div class="check-info">
                    <strong class="check-title">Canal oficial: {{ CONTACT_EMAIL }}</strong>
                    <span class="check-desc">Atendimento direto pela GDR AI SOLUTIONS LTDA (Santo André, SP).</span>
                  </div>
                </div>

                <div class="check-item">
                  <div class="check-badge" aria-hidden="true">
                    <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
                      <polyline points="20 6 9 17 4 12"></polyline>
                    </svg>
                  </div>
                  <div class="check-info">
                    <strong class="check-title">Processamento 100% local antes do envio</strong>
                    <span class="check-desc">Seus dados permanecem no navegador até você escolher enviar por e-mail ou copiar.</span>
                  </div>
                </div>

                <div class="check-item">
                  <div class="check-badge" aria-hidden="true">
                    <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
                      <polyline points="20 6 9 17 4 12"></polyline>
                    </svg>
                  </div>
                  <div class="check-info">
                    <strong class="check-title">Transparência LGPD</strong>
                    <span class="check-desc">Consulte nossa <a href="/privacidade.html" class="inline-priv-link">Política de Privacidade</a> a qualquer momento.</span>
                  </div>
                </div>
              </div>
            </div>

            <div class="key-preview-panel font-mono" aria-label="Prévia Local do Briefing">
              <div class="preview-header">
                <span class="preview-label">PRÉVIA LOCAL DO BRIEFING (WEBCRYPTO)</span>
                <span class="entropy-tag" :class="{ 'entropy-optimal': briefingCompleteness >= 80, 'entropy-empty': briefingCompleteness === 0 }">
                  COMPLETUDE: {{ briefingCompleteness }}%
                </span>
              </div>

              <div class="entropy-bar-track" role="progressbar" aria-label="Completude do briefing" :aria-valuenow="briefingCompleteness" aria-valuemin="0" aria-valuemax="100">
                <div class="entropy-bar-fill" :class="{ 'bar-optimal': briefingCompleteness >= 80 }" :style="{ transform: `scaleX(${briefingCompleteness / 100})` }"></div>
              </div>

              <div class="preview-rows">
                <div class="p-row">
                  <span class="p-key">PROTOCOLO:</span>
                  <span class="p-val code-highlight">{{ previewProtocol }}</span>
                </div>
                <div class="p-row">
                  <span class="p-key">DESTINO:</span>
                  <span class="p-val">{{ CONTACT_EMAIL }}</span>
                </div>
                <div class="p-row">
                  <span class="p-key">HASH SHA-256:</span>
                  <span class="p-val">{{ liveHashDigest.slice(0, 18) }}...{{ liveHashDigest.slice(-8) }}</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Right Column -->
          <div class="genesis-right">
            <!-- Generated Briefing State -->
            <div v-if="generatedBriefing" class="certificate-container" role="region" aria-label="Briefing estruturado pronto">
              <div class="cert-header">
                <div class="cert-seal" aria-hidden="true">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                    <polyline points="20 6 9 17 4 12"></polyline>
                  </svg>
                </div>
                <div class="cert-meta">
                  <div class="cert-badge-row">
                    <span class="status-live-chip font-mono">● BRIEFING PRONTO</span>
                    <span class="protocol-chip font-mono">{{ generatedBriefing.protocol }}</span>
                  </div>
                  <h3 class="cert-title">Briefing Estruturado no Navegador</h3>
                  <p class="cert-sub font-mono">Escolha abaixo enviar pelo seu cliente de e-mail, copiar o texto ou baixar o JSON.</p>
                </div>
              </div>

              <div class="cert-fields-grid font-mono">
                <div class="field-item">
                  <div class="f-header">
                    <span class="f-label">ASSUNTO DO E-MAIL</span>
                  </div>
                  <div class="f-value text-teal">{{ generatedBriefing.subject }}</div>
                </div>

                <div class="field-item">
                  <div class="f-header">
                    <span class="f-label">RESUMO FORMATADO</span>
                    <button
                      type="button"
                      class="copy-chip"
                      @click="copyToClipboard(generatedBriefing.bodyText, 'body')"
                    >
                      {{ copiedField === 'body' ? 'COPIADO ✓' : 'COPIAR BRIEFING' }}
                    </button>
                  </div>
                  <pre class="code-box briefing-pre">{{ generatedBriefing.bodyText }}</pre>
                </div>
              </div>

              <div class="briefing-actions-stack">
                <a class="manifest-download-btn mailto-btn font-mono" :href="mailtoUrl">
                  ABRIR NO E-MAIL ({{ CONTACT_EMAIL }})
                </a>
                <button
                  type="button"
                  class="btn-secondary-local font-mono"
                  @click="downloadJsonBriefing"
                >
                  BAIXAR BRIEFING (.JSON)
                </button>
              </div>

              <div class="cert-actions">
                <BaseButton
                  variant="outline"
                  size="md"
                  text="PREPARAR OUTRO CONTATO"
                  @click="resetForm"
                />
              </div>
            </div>

            <!-- Form State -->
            <form v-else class="lead-terminal-form" @submit.prevent="submitBriefing">
              <div class="form-instructions font-mono">
                <span class="prompt-symbol">&gt;_</span>
                <span>Preencha os campos para montar o briefing local:</span>
              </div>

              <div class="input-block">
                <label for="lead-name" class="input-label font-mono">
                  {{ trackType === 'b2b_project' ? 'SEU NOME / RESPONSÁVEL' : 'SEU NOME COMPLETO' }}
                  <span class="required" aria-label="obrigatório">*</span>
                </label>
                <div class="input-field-wrapper">
                  <input
                    id="lead-name"
                    v-model="name"
                    type="text"
                    required
                    autocomplete="name"
                    :placeholder="trackType === 'b2b_project' ? 'Ex: Ana Paula Ferreira' : 'Ex: Carlos Henrique'"
                    class="terminal-input font-mono"
                  />
                </div>
              </div>

              <div class="input-block">
                <div class="input-label-row">
                  <label for="lead-email" class="input-label font-mono">
                    E-MAIL DE RETORNO
                    <span class="required" aria-label="obrigatório">*</span>
                  </label>
                  <span v-if="email && !isEmailValid && emailTouched" class="field-error-hint font-mono">
                    Formato de e-mail inválido
                  </span>
                </div>
                <div class="input-field-wrapper">
                  <input
                    id="lead-email"
                    v-model="email"
                    type="email"
                    required
                    inputmode="email"
                    autocomplete="email"
                    autocapitalize="none"
                    spellcheck="false"
                    :class="{ 'has-error': email && !isEmailValid && emailTouched }"
                    placeholder="voce@empresa.com.br"
                    class="terminal-input font-mono"
                    @blur="emailTouched = true"
                  />
                </div>
              </div>

              <template v-if="trackType === 'b2b_project'">
                <div class="input-row-2col">
                  <div class="input-block">
                    <label for="lead-company" class="input-label font-mono">EMPRESA / ORGANIZAÇÃO:</label>
                    <input
                      id="lead-company"
                      v-model="company"
                      type="text"
                      autocomplete="organization"
                      placeholder="Ex: Empresa Exemplo Ltda"
                      class="terminal-input font-mono"
                    />
                  </div>

                  <div class="input-block">
                    <label for="lead-service" class="input-label font-mono">FRENTE DE INTERESSE:</label>
                    <select id="lead-service" v-model="serviceInterest" class="terminal-select font-mono">
                      <option value="Soluções com IA">Soluções com IA</option>
                      <option value="Tratamento de Dados">Tratamento de Dados</option>
                      <option value="Aplicativos Android e Web">Aplicativos Android e Web</option>
                      <option value="Hospedagem e Serviços">Hospedagem e Serviços</option>
                      <option value="Parceria / P&D Basalt ID">Parceria / P&amp;D Basalt ID</option>
                    </select>
                  </div>
                </div>
              </template>

              <template v-else>
                <div class="input-block">
                  <label for="lead-topic" class="input-label font-mono">ASSUNTO:</label>
                  <select id="lead-topic" v-model="supportTopic" class="terminal-select font-mono">
                    <option value="Suporte a aplicativo">Suporte a aplicativo (Google Play / Web)</option>
                    <option value="Privacidade / LGPD">Solicitação sobre dados pessoais (LGPD)</option>
                    <option value="Projeto sob medida">Orçamento para projeto pessoal</option>
                    <option value="Outro">Outro assunto</option>
                  </select>
                </div>
              </template>

              <div class="input-block">
                <label for="lead-notes" class="input-label font-mono">DESCRIÇÃO DO PROJETO OU MENSAGEM:</label>
                <textarea
                  id="lead-notes"
                  v-model="userNotes"
                  rows="3"
                  :placeholder="trackType === 'b2b_project' ? 'Ex: Precisamos automatizar triagem de documentos com IA e integrar ao nosso ERP.' : 'Ex: Dúvida sobre o funcionamento ou dados de um aplicativo.'"
                  class="terminal-textarea font-mono"
                ></textarea>
              </div>

              <div v-if="errorMessage" class="error-strip font-mono" role="alert">
                <span>{{ errorMessage }}</span>
              </div>

              <div class="submit-action-wrapper">
                <BaseButton
                  type="submit"
                  variant="primary"
                  size="lg"
                  :scramble="true"
                  text="GERAR BRIEFING DE CONTATO"
                />
              </div>

              <div class="security-disclaimer font-mono">
                <span>
                  Este formulário prepara o briefing localmente no seu navegador sem enviar dados a terceiros. Consulte nossa
                  <a href="/privacidade.html" class="inline-priv-link">Política de Privacidade</a>.
                </span>
              </div>
            </form>
          </div>
        </div>

        <div class="genesis-trust-bar font-mono">
          <div class="trust-column trust-col-left">
            <div class="trust-chip">
              <div class="chip-header">
                <span class="chip-dot" aria-hidden="true"></span>
                <strong>GDR AI SOLUTIONS LTDA</strong>
              </div>
              <span class="chip-desc">CNPJ 60.755.777/0001-98</span>
            </div>
            <div class="trust-chip">
              <div class="chip-header">
                <span class="chip-dot" aria-hidden="true"></span>
                <strong>SANTO ANDRÉ · SP</strong>
              </div>
              <span class="chip-desc">Atuação nacional e remota</span>
            </div>
          </div>
          <div class="trust-column trust-col-right">
            <div class="trust-chip">
              <div class="chip-header">
                <span class="chip-dot" aria-hidden="true"></span>
                <strong>CANAL DIRETO</strong>
              </div>
              <span class="chip-desc">{{ CONTACT_EMAIL }}</span>
            </div>
            <div class="trust-chip">
              <div class="chip-header">
                <span class="chip-dot" aria-hidden="true"></span>
                <strong>PRIVACIDADE LGPD</strong>
              </div>
              <span class="chip-desc">Política publicada em /privacidade.html</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.waitlist-section {
  padding: calc(var(--space-16) + var(--space-8)) 0;
  background: var(--bg-canvas);
  position: relative;
  overflow: hidden;
}

.waitlist-section::before {
  content: '';
  position: absolute;
  top: 15%;
  left: 50%;
  transform: translateX(-50%);
  width: 900px;
  height: 450px;
  background: radial-gradient(circle, rgba(124, 181, 141, 0.07) 0%, rgba(154, 203, 168, 0.03) 50%, transparent 80%);
  pointer-events: none;
  z-index: 0;
}

.section-intro {
  margin-bottom: var(--space-12);
  position: relative;
  z-index: 1;
  text-align: center;
}

.section-title {
  font-size: clamp(28px, 3.8vw, 46px);
  font-weight: 700;
  letter-spacing: -0.02em;
  line-height: 1.15;
  color: var(--text-primary);
  margin-bottom: var(--space-4);
}

.section-subtitle {
  font-size: 16px;
  color: var(--text-secondary);
  max-width: 680px;
  margin: 0 auto;
  line-height: 1.6;
}

.direct-email-link,
.inline-priv-link {
  color: var(--brand-on-bg);
  text-decoration: underline;
  text-underline-offset: 3px;
}

.genesis-card {
  position: relative;
  z-index: 1;
  background: var(--bg-surface);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-xl);
  overflow: hidden;
  box-shadow: var(--shadow-lg);
  display: flex;
  flex-direction: column;
}

.mode-tabs {
  display: grid;
  grid-template-columns: 1fr 1fr;
  background: var(--bg-sunken);
  border-bottom: 1px solid var(--border-default);
}

.mode-tab-btn {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-4) var(--space-10);
  min-height: 52px;
  background: transparent;
  border: none;
  border-bottom: 2px solid transparent;
  color: var(--text-secondary);
  cursor: pointer;
  text-align: left;
  transition: color var(--transition-fast), background-color var(--transition-fast), border-color var(--transition-fast);
  position: relative;
}

.mode-tab-btn:first-child {
  border-right: 1px solid var(--border-default);
}

.mode-tab-btn:hover {
  color: var(--text-primary);
  background: rgba(255, 255, 255, 0.02);
}

.mode-tab-btn.active {
  color: var(--brand-on-bg);
  background: rgba(124, 181, 141, 0.08);
  border-bottom-color: var(--brand-on-bg);
}

.tab-svg {
  color: var(--text-secondary);
  transition: color var(--transition-fast);
  flex-shrink: 0;
}

.mode-tab-btn.active .tab-svg {
  color: var(--brand-on-bg);
}

.tab-content-text {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.tab-title {
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.05em;
}

.tab-sub {
  font-size: 12px;
  color: var(--text-secondary);
  letter-spacing: 0.02em;
}

.active-dot {
  position: absolute;
  right: 20px;
  top: 50%;
  transform: translateY(-50%);
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--brand-fill);
  box-shadow: 0 2px 8px rgba(124, 181, 141, 0.5);
}

.genesis-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  min-height: 540px;
}

.genesis-left {
  padding: var(--space-8) var(--space-10);
  background: radial-gradient(circle at 15% 20%, rgba(124, 181, 141, 0.09) 0%, rgba(7, 10, 12, 0.95) 75%);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: var(--space-6);
}

.left-main-stack {
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
}

.track-header {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.track-tag {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  font-weight: 700;
  color: var(--state-ok);
  background: rgba(154, 203, 168, 0.12);
  border: 1px solid rgba(154, 203, 168, 0.3);
  border-radius: var(--radius-pill);
  padding: 4px 12px;
  width: fit-content;
}

.status-indicator {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--state-ok);
  box-shadow: 0 1px 6px rgba(154, 203, 168, 0.6);
}

.track-heading {
  font-size: clamp(22px, 2.4vw, 30px);
  color: var(--text-primary);
  line-height: 1.25;
}

.track-desc {
  font-size: 14.5px;
  color: var(--text-secondary);
  line-height: 1.6;
}

.track-checklist {
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
}

.check-item {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  line-height: 1.45;
}

.check-badge {
  width: 18px;
  height: 18px;
  border-radius: var(--radius-xs);
  background: rgba(124, 181, 141, 0.15);
  border: 1px solid rgba(124, 181, 141, 0.4);
  color: var(--brand-on-bg);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  margin-top: 2px;
}

.check-info {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.check-title {
  color: var(--text-primary);
  font-size: 13px;
  font-weight: 600;
  font-family: var(--font-sans);
}

.check-desc {
  color: var(--text-secondary);
  font-size: 12.5px;
  font-family: var(--font-sans);
  line-height: 1.45;
}

.key-preview-panel {
  background: rgba(7, 10, 12, 0.9);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-md);
  padding: var(--space-4);
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

.preview-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  font-size: 11px;
  color: var(--text-secondary);
}

.entropy-tag {
  color: var(--brand-on-bg);
  font-weight: 700;
  font-variant-numeric: tabular-nums;
}

.entropy-tag.entropy-empty {
  color: var(--text-secondary);
}

.entropy-tag.entropy-optimal {
  color: var(--state-ok);
}

.entropy-bar-track {
  width: 100%;
  height: 3px;
  background: rgba(255, 255, 255, 0.08);
  border-radius: var(--radius-pill);
  overflow: hidden;
  margin: 3px 0 6px;
}

.entropy-bar-fill {
  height: 100%;
  width: 100%;
  transform-origin: left;
  background: linear-gradient(90deg, var(--brand-fill), var(--state-ok));
  transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1);
}

.preview-rows {
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 12px;
}

.p-row {
  display: grid;
  grid-template-columns: 110px 1fr;
  gap: 8px;
  align-items: center;
}

.p-key {
  color: var(--text-secondary);
  font-size: 11px;
  letter-spacing: 0.04em;
}

.p-val {
  color: var(--text-secondary);
  word-break: break-all;
  font-variant-numeric: tabular-nums;
}

.code-highlight {
  color: var(--state-ok);
  font-weight: 600;
}

.genesis-right {
  padding: var(--space-8) var(--space-10);
  background: var(--bg-sunken);
  border-left: 1px solid var(--border-default);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: var(--space-6);
}

.lead-terminal-form {
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
}

.form-instructions {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  color: var(--text-secondary);
  margin-bottom: var(--space-1);
}

.prompt-symbol {
  color: var(--brand-on-bg);
  font-weight: 700;
}

.input-block {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.input-label-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.input-label {
  font-size: 10.5px;
  font-weight: 600;
  color: var(--text-secondary);
  letter-spacing: 0.05em;
  display: flex;
  gap: 4px;
}

.field-error-hint {
  font-size: 10px;
  color: var(--state-danger);
}

.required {
  color: var(--state-danger);
}

.input-row-2col {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-3);
}

.terminal-input,
.terminal-select,
.terminal-textarea {
  width: 100%;
  background: var(--bg-field);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-md);
  color: var(--text-primary);
  font-size: 13px;
  padding: 11px 14px;
  min-height: 44px;
  outline: none;
  caret-color: var(--brand-on-bg);
  transition: color var(--transition-fast), background-color var(--transition-fast), border-color var(--transition-fast), box-shadow var(--transition-fast);
}

.terminal-input:focus,
.terminal-select:focus,
.terminal-textarea:focus {
  border-color: var(--brand-on-bg);
  box-shadow: 0 4px 16px rgba(124, 181, 141, 0.22);
  background: var(--bg-sunken);
}

.terminal-input.has-error {
  border-color: var(--state-danger);
}

.terminal-select {
  cursor: pointer;
}

.terminal-textarea {
  resize: vertical;
  min-height: 76px;
}

.error-strip {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 14px;
  background: var(--state-danger-bg);
  border: 1px solid rgba(168, 66, 50, 0.35);
  border-radius: var(--radius-sm);
  color: var(--state-danger);
  font-size: 11.5px;
}

.submit-action-wrapper {
  margin-top: var(--space-2);
  width: 100%;
}

.submit-action-wrapper :deep(.btn-kinetic) {
  width: 100%;
  display: flex;
  justify-content: center;
}

.security-disclaimer {
  font-size: 11px;
  color: var(--text-secondary);
  text-align: center;
  line-height: 1.5;
}

.certificate-container {
  display: flex;
  flex-direction: column;
  gap: var(--space-5);
}

.cert-header {
  display: flex;
  align-items: flex-start;
  gap: var(--space-4);
}

.cert-seal {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background: rgba(154, 203, 168, 0.15);
  border: 1px solid rgba(154, 203, 168, 0.4);
  color: var(--state-ok);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.cert-meta {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.cert-badge-row {
  display: flex;
  gap: 8px;
  font-size: 10px;
}

.status-live-chip {
  color: var(--state-ok);
  font-weight: 700;
}

.protocol-chip {
  color: var(--text-secondary);
}

.cert-title {
  font-size: 20px;
  color: var(--text-primary);
  font-weight: 700;
}

.cert-sub {
  font-size: 12.5px;
  color: var(--text-secondary);
  line-height: 1.5;
}

.cert-fields-grid {
  background: var(--bg-canvas);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-lg);
  padding: var(--space-4);
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.field-item {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.f-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.f-label {
  font-size: 10px;
  color: var(--text-secondary);
  letter-spacing: 0.05em;
}

.copy-chip {
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid var(--border-default);
  color: var(--text-secondary);
  font-size: 10px;
  padding: 9px 10px;
  min-height: 44px;
  border-radius: var(--radius-xs);
  cursor: pointer;
}

.copy-chip:hover {
  color: var(--brand-on-bg);
  border-color: var(--brand-on-bg);
}

.f-value {
  font-size: 12px;
  word-break: break-word;
}

.text-teal {
  color: var(--brand-on-bg);
  font-weight: 600;
}

.code-box {
  color: var(--text-primary);
  background: rgba(255, 255, 255, 0.02);
  padding: 10px;
  border-radius: var(--radius-xs);
  border: 1px dashed var(--border-default);
}

.briefing-pre {
  margin: 0;
  font-family: var(--font-mono);
  font-size: 11.5px;
  line-height: 1.5;
  white-space: pre-wrap;
  word-break: break-word;
}

.briefing-actions-stack {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.manifest-download-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  min-height: 44px;
  padding: 10px 14px;
  background: var(--brand-fill);
  border: none;
  border-radius: var(--radius-sm);
  color: var(--brand-fill-ink);
  font-weight: 700;
  font-size: 11.5px;
  text-align: center;
  cursor: pointer;
  transition: background var(--transition-fast);
}

.manifest-download-btn:hover {
  background: var(--brand-fill-hover);
}

.btn-secondary-local {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  min-height: 44px;
  padding: 10px 14px;
  background: var(--bg-elevated);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm);
  color: var(--text-primary);
  font-weight: 600;
  font-size: 11.5px;
  cursor: pointer;
}

.btn-secondary-local:hover {
  border-color: var(--brand-on-bg);
  color: var(--brand-on-bg);
}

.cert-actions {
  display: flex;
  justify-content: flex-end;
}

.genesis-trust-bar {
  display: grid;
  grid-template-columns: 1fr 1fr;
  background: var(--bg-sunken);
  border-top: 1px solid var(--border-default);
}

.trust-column {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-6);
  padding: var(--space-4) var(--space-10);
  align-items: center;
}

.trust-col-left {
  border-right: 1px solid var(--border-default);
}

.trust-chip {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.chip-header {
  display: flex;
  align-items: center;
  gap: 8px;
}

.trust-chip strong {
  font-size: 12px;
  color: var(--text-primary);
  letter-spacing: 0.04em;
}

.chip-dot {
  width: 5px;
  height: 5px;
  border-radius: 50%;
  background: var(--brand-fill);
  flex-shrink: 0;
}

.chip-desc {
  font-size: 12px;
  color: var(--text-secondary);
}

@media (max-width: 990px) {
  .genesis-grid {
    grid-template-columns: 1fr;
  }

  .genesis-right {
    border-left: none;
    border-top: 1px solid var(--border-default);
  }

  .genesis-trust-bar {
    grid-template-columns: 1fr;
  }

  .trust-col-left {
    border-right: none;
    border-bottom: 1px solid var(--border-default);
  }

  .trust-column {
    padding: var(--space-4) var(--space-8);
  }
}

@media (max-width: 640px) {
  .mode-tabs {
    grid-template-columns: 1fr;
  }

  .mode-tab-btn:first-child {
    border-right: none;
    border-bottom: 1px solid var(--border-default);
  }

  .mode-tab-btn {
    padding: var(--space-3) var(--space-6);
  }

  .genesis-left, .genesis-right {
    padding: var(--space-6);
  }

  .input-row-2col {
    grid-template-columns: 1fr;
  }

  .trust-column {
    grid-template-columns: 1fr;
    padding: var(--space-4) var(--space-6);
    gap: var(--space-3);
  }
}
</style>
