<script setup lang="ts">
import { ref, computed } from 'vue';
import TerminalBox from '../common/TerminalBox.vue';
import BaseBadge from '../common/BaseBadge.vue';
import { runShowcaseScenario, ShowcaseResult, ShowcaseScenario } from '../../services/showcase';

type ViewMode = 'executive' | 'technical';
type SimState = 'idle' | 'processing' | 'approved' | 'refused';

const activeTab = ref<ShowcaseScenario>('ai_automation');
const viewMode = ref<ViewMode>('executive');
const simState = ref<SimState>('idle');
const isLoading = ref(false);

// Interactive inputs across the 4 showcase scenarios
const aiDemandType = ref<'suporte' | 'triagem_docs' | 'vendas'>('triagem_docs');
const aiChannel = ref<'whatsapp' | 'web' | 'erp'>('whatsapp');
const dataVolume = ref(12500);
const dataMaskingLevel = ref<'padrao_lgpd' | 'estrito'>('padrao_lgpd');
const appPlatform = ref<'android' | 'web' | 'hibrido'>('android');
const appOfflineSync = ref(true);
const birthDate = ref('2001-05-12');

const lastResult = ref<ShowcaseResult | null>(null);

const scenarioData = computed(() => {
  switch (activeTab.value) {
    case 'ai_automation':
      return {
        partnerName: 'Automação & Agentes de IA',
        partnerCategory: 'Fluxos Inteligentes sob Medida',
        badge: 'SOLUÇÕES COM IA',
        rule: 'Classificação e extração com schema tipado',
        explainer: 'Simule como um assistente de IA da GDR AI Solutions interpreta demandas recebidas e entrega uma resposta estruturada para o seu sistema.',
        tunnelNode: 'ORQUESTRADOR IA',
        tunnelRule: 'VALIDAÇÃO DE SCHEMA & FALLBACK'
      };
    case 'data_pipeline':
      return {
        partnerName: 'Pipeline de Dados & LGPD',
        partnerCategory: 'Tratamento, Limpeza e Minimização',
        badge: 'DADOS & ANÁLISE',
        rule: 'Higienização e mascaramento antes do consumo analítico',
        explainer: 'Veja como organizamos e sanitizamos registros operacionais antes de alimentar painéis e relatórios, reduzindo exposição desnecessária.',
        tunnelNode: 'FILTRO DE DADOS',
        tunnelRule: 'MINIMIZAÇÃO CONFORME LGPD'
      };
    case 'apps_delivery':
      return {
        partnerName: 'Aplicativos Android & Web',
        partnerCategory: 'Do Protótipo à Publicação na Google Play',
        badge: 'APPS & WEB',
        rule: 'Entrega com privacidade, build assinado e telemetria',
        explainer: 'Simule a preparação de release de um aplicativo desenvolvido pela GDR AI Solutions para Android, Web ou operação híbrida.',
        tunnelNode: 'ESTEIRA DE RELEASE',
        tunnelRule: 'BUILD ASSINADO & CONFORMIDADE'
      };
    case 'basalt_lab':
      return {
        partnerName: 'Basalt ID (Lab P&D)',
        partnerCategory: 'Pesquisa Autoral · GDR AI Solutions',
        badge: 'P&D EM DESENVOLVIMENTO',
        rule: 'Predicado conceitual: idade >= 18 anos',
        explainer: 'Projeto de P&D próprio da GDR AI Solutions para comprovação de atributos com mínima exposição de dados. Simulação local no navegador — sem prova criptográfica em produção.',
        tunnelNode: 'CONCEITO ZKP',
        tunnelRule: 'OBJETIVO: NÃO RETER DADO BRUTO'
      };
  }
});

const scenarioOrder: ShowcaseScenario[] = ['ai_automation', 'data_pipeline', 'apps_delivery', 'basalt_lab'];
const scenarioIds: Record<ShowcaseScenario, string> = {
  ai_automation: 'scenario-ai',
  data_pipeline: 'scenario-data',
  apps_delivery: 'scenario-apps',
  basalt_lab: 'scenario-basalt'
};

function selectTab(tab: ShowcaseScenario) {
  activeTab.value = tab;
  simState.value = 'idle';
  lastResult.value = null;
}

function onScenarioKeydown(event: KeyboardEvent) {
  if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
  event.preventDefault();
  const current = scenarioOrder.indexOf(activeTab.value);
  const next = event.key === 'Home' ? 0 : event.key === 'End' ? scenarioOrder.length - 1 :
    (current + (event.key === 'ArrowRight' ? 1 : -1) + scenarioOrder.length) % scenarioOrder.length;
  const targetTab = scenarioOrder[next];
  selectTab(targetTab);
  document.getElementById(scenarioIds[targetTab])?.focus();
}

const viewOrder: ViewMode[] = ['executive', 'technical'];
function onViewKeydown(event: KeyboardEvent) {
  if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
  event.preventDefault();
  const current = viewOrder.indexOf(viewMode.value);
  const next = event.key === 'Home' ? 0 : event.key === 'End' ? viewOrder.length - 1 :
    (current + (event.key === 'ArrowRight' ? 1 : -1) + viewOrder.length) % viewOrder.length;
  viewMode.value = viewOrder[next];
  document.getElementById(`view-${viewOrder[next]}`)?.focus();
}

function runSimulation() {
  isLoading.value = true;
  simState.value = 'processing';
  lastResult.value = null;

  setTimeout(() => {
    const res = runShowcaseScenario({
      scenario: activeTab.value,
      aiDemandType: aiDemandType.value,
      aiChannel: aiChannel.value,
      dataVolume: dataVolume.value,
      dataMaskingLevel: dataMaskingLevel.value,
      appPlatform: appPlatform.value,
      appOfflineSync: appOfflineSync.value,
      birthDate: birthDate.value
    });
    lastResult.value = res;
    simState.value = 'approved';
    isLoading.value = false;
  }, 180);
}

function runResetOrCancel() {
  isLoading.value = false;
  simState.value = 'refused';
  lastResult.value = null;
}

function resetSimulator() {
  simState.value = 'idle';
  lastResult.value = null;
}
</script>

<template>
  <section id="showcase" class="simulator-section">
    <div class="container">
      <div class="section-header">
        <div class="header-tag">
          <BaseBadge variant="zkp" pulse>SHOWCASE INTERATIVO</BaseBadge>
        </div>
        <h2 class="section-title decode-on-scroll">
          Arquitetura em Ação &amp; Lab Basalt ID
        </h2>
        <p class="section-desc decode-on-scroll">
          Explore na prática como estruturamos soluções com IA, pipelines de dados, aplicativos e nossa linha própria de P&amp;D (<strong>Basalt ID</strong>). Todas as execuções abaixo rodam localmente no seu navegador como demonstração conceitual.
        </p>
      </div>

      <!-- Scenarios Selector Tabs -->
      <div class="scenarios-bar font-mono" role="tablist" aria-label="Cenários do showcase" @keydown="onScenarioKeydown">
        <button
          class="scenario-tab"
          id="scenario-ai" role="tab" aria-controls="scenario-panel"
          :aria-selected="activeTab === 'ai_automation'" :tabindex="activeTab === 'ai_automation' ? 0 : -1"
          :class="{ active: activeTab === 'ai_automation' }"
          @click="selectTab('ai_automation')"
        >
          <span class="tab-index">[01]</span>
          <span class="tab-name">IA APLICADA</span>
        </button>

        <button
          class="scenario-tab"
          id="scenario-data" role="tab" aria-controls="scenario-panel"
          :aria-selected="activeTab === 'data_pipeline'" :tabindex="activeTab === 'data_pipeline' ? 0 : -1"
          :class="{ active: activeTab === 'data_pipeline' }"
          @click="selectTab('data_pipeline')"
        >
          <span class="tab-index">[02]</span>
          <span class="tab-name">DADOS &amp; LGPD</span>
        </button>

        <button
          class="scenario-tab"
          id="scenario-apps" role="tab" aria-controls="scenario-panel"
          :aria-selected="activeTab === 'apps_delivery'" :tabindex="activeTab === 'apps_delivery' ? 0 : -1"
          :class="{ active: activeTab === 'apps_delivery' }"
          @click="selectTab('apps_delivery')"
        >
          <span class="tab-index">[03]</span>
          <span class="tab-name">APPS &amp; MOBILE</span>
        </button>

        <button
          class="scenario-tab"
          id="scenario-basalt" role="tab" aria-controls="scenario-panel"
          :aria-selected="activeTab === 'basalt_lab'" :tabindex="activeTab === 'basalt_lab' ? 0 : -1"
          :class="{ active: activeTab === 'basalt_lab' }"
          @click="selectTab('basalt_lab')"
        >
          <span class="tab-index">[04]</span>
          <span class="tab-name">LAB: BASALT ID</span>
        </button>
      </div>

      <!-- 3-Column Bilateral Stage -->
      <div id="scenario-panel" class="bilateral-stage" role="tabpanel" :aria-labelledby="scenarioIds[activeTab]">
        <!-- COLUMN 1: Entrada & Parâmetros -->
        <div class="stage-column vault-column">
          <div class="device-mockup">
            <div class="device-speaker-bar">
              <span class="device-camera"></span>
            </div>

            <div class="device-screen">
              <div class="enclave-status-bar font-mono">
                <span class="enclave-pill">
                  <span class="enclave-dot"></span>
                  GDR AI // SIMULADOR LOCAL
                </span>
                <span class="countdown-tag">CLIENT-SIDE</span>
              </div>

              <div class="vault-prompt">
                <div class="prompt-meta">
                  <span class="partner-badge font-mono">{{ scenarioData.badge }}</span>
                  <span class="prompt-time font-mono">MODO DEMO</span>
                </div>

                <h3 class="partner-title">{{ scenarioData.partnerName }}</h3>
                <p class="partner-category">{{ scenarioData.partnerCategory }}</p>

                <div class="request-box">
                  <span class="request-label font-mono">OBJETIVO DA SOLUÇÃO:</span>
                  <p class="request-text"><strong>{{ scenarioData.rule }}</strong></p>
                </div>

                <p class="scenario-copy">{{ scenarioData.explainer }}</p>

                <div class="local-inputs-container">
                  <div class="local-storage-tag font-mono">
                    <span>PARÂMETROS DA SIMULAÇÃO (NO NAVEGADOR):</span>
                  </div>

                  <!-- 01: AI -->
                  <div v-if="activeTab === 'ai_automation'" class="input-group">
                    <label for="showcase-ai-demand" class="input-label font-mono">FLUXO DE AUTOMAÇÃO:</label>
                    <select id="showcase-ai-demand" v-model="aiDemandType" class="vault-input font-mono" :disabled="isLoading">
                      <option value="triagem_docs">Triagem e extração de documentos</option>
                      <option value="suporte">Assistente de suporte técnico</option>
                      <option value="vendas">Qualificação de atendimento comercial</option>
                    </select>
                    <label for="showcase-ai-channel" class="input-label font-mono">CANAL DE INTEGRAÇÃO:</label>
                    <select id="showcase-ai-channel" v-model="aiChannel" class="vault-input font-mono" :disabled="isLoading">
                      <option value="whatsapp">WhatsApp Business API</option>
                      <option value="web">Portal Web / Chat</option>
                      <option value="erp">Webhook / ERP Interno</option>
                    </select>
                  </div>

                  <!-- 02: Data -->
                  <div v-else-if="activeTab === 'data_pipeline'" class="input-group">
                    <label for="showcase-data-volume" class="input-label font-mono">VOLUME DE REGISTROS NO LOTE:</label>
                    <input
                      id="showcase-data-volume"
                      v-model.number="dataVolume"
                      type="number"
                      min="100"
                      max="1000000"
                      step="500"
                      class="vault-input font-mono"
                      :disabled="isLoading"
                    />
                    <label for="showcase-data-mask" class="input-label font-mono">NÍVEL DE TRATAMENTO LGPD:</label>
                    <select id="showcase-data-mask" v-model="dataMaskingLevel" class="vault-input font-mono" :disabled="isLoading">
                      <option value="padrao_lgpd">Mascaramento padrão LGPD</option>
                      <option value="estrito">Pseudonimização estrita (export limpo)</option>
                    </select>
                  </div>

                  <!-- 03: Apps -->
                  <div v-else-if="activeTab === 'apps_delivery'" class="input-group">
                    <label for="showcase-app-platform" class="input-label font-mono">PLATAFORMA ALVO:</label>
                    <select id="showcase-app-platform" v-model="appPlatform" class="vault-input font-mono" :disabled="isLoading">
                      <option value="android">Android Nativo / Google Play</option>
                      <option value="web">Aplicação Web / PWA</option>
                      <option value="hibrido">Android + Web Compartilhado</option>
                    </select>
                    <label for="showcase-app-offline" class="input-label font-mono">MODO DE OPERAÇÃO:</label>
                    <select id="showcase-app-offline" v-model="appOfflineSync" class="vault-input font-mono" :disabled="isLoading">
                      <option :value="true">Suporte offline com sincronização local</option>
                      <option :value="false">Online-first (API em tempo real)</option>
                    </select>
                  </div>

                  <!-- 04: Lab Basalt ID -->
                  <div v-else class="input-group">
                    <label for="vault-birth-date" class="input-label font-mono">DATA DE NASCIMENTO (SIMULAÇÃO):</label>
                    <input
                      id="vault-birth-date"
                      v-model="birthDate"
                      type="date"
                      class="vault-input font-mono"
                      :disabled="isLoading"
                    />
                    <span class="input-hint font-mono">
                      * Dica: teste uma data &lt; 18 anos (ex: 2012-05-12) para ver a resposta de recusa mínima.
                    </span>
                  </div>
                </div>

                <div class="vault-actions">
                  <button
                    class="btn-biometric font-mono"
                    :disabled="isLoading"
                    @click="runSimulation"
                  >
                    <span>{{ isLoading ? 'SIMULANDO...' : 'EXECUTAR DEMONSTRAÇÃO' }}</span>
                  </button>

                  <button
                    class="btn-reject font-mono"
                    :disabled="isLoading"
                    @click="runResetOrCancel"
                  >
                    LIMPAR / INTERROMPER FLUXO
                  </button>
                </div>

                <div class="hardware-seal font-mono">
                  <span>EXECUÇÃO LOCAL · NENHUM DADO É ENVIADO A SERVIDOR</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- COLUMN 2: Pipeline / Filtro -->
        <div class="stage-column tunnel-column">
          <div class="tunnel-box font-mono">
            <div class="tunnel-node tunnel-origin">
              <span class="node-tag">ENTRADA</span>
              <span class="node-state">PARÂMETROS LOCAIS</span>
            </div>

            <div class="pipeline-visual">
              <div class="pipeline-track">
                <span class="data-packet" :class="{ transmitting: isLoading }"></span>
              </div>
              <div class="shield-blocker">
                <div class="shield-badge">
                  <span class="shield-text">{{ scenarioData.tunnelNode }}</span>
                </div>
                <span class="shield-rule">{{ scenarioData.tunnelRule }}</span>
              </div>
            </div>

            <div class="retention-counter">
              <span class="retention-num">100%</span>
              <span class="retention-label">EXECUÇÃO NO NAVEGADOR</span>
            </div>

            <div class="tunnel-specs">
              <div class="spec-item">
                <span class="spec-k">AMBIENTE:</span>
                <span class="spec-v">Demo estática</span>
              </div>
              <div class="spec-item">
                <span class="spec-k">PRIVACIDADE:</span>
                <span class="spec-v">Sem coleta oculta</span>
              </div>
              <div class="spec-item">
                <span class="spec-k">BASE LEGAL:</span>
                <span class="spec-v">LGPD Art. 6º, III</span>
              </div>
            </div>

            <div class="tunnel-node tunnel-dest">
              <span class="node-tag">SAÍDA</span>
              <span class="node-state">RESULTADO ESTRUTURADO</span>
            </div>
          </div>
        </div>

        <!-- COLUMN 3: Saída Executiva / Técnica -->
        <div class="stage-column partner-column">
          <div class="partner-panel">
            <div class="partner-header">
              <div class="partner-info">
                <span class="partner-label font-mono">SAÍDA DA DEMONSTRAÇÃO:</span>
                <h4 class="partner-name">{{ scenarioData.partnerName }}</h4>
              </div>

              <div class="view-switch font-mono" role="tablist" aria-label="Visualização do resultado" @keydown="onViewKeydown">
                <button
                  class="switch-btn"
                  id="view-executive" role="tab" aria-controls="result-panel"
                  :aria-selected="viewMode === 'executive'" :tabindex="viewMode === 'executive' ? 0 : -1"
                  :class="{ active: viewMode === 'executive' }"
                  @click="viewMode = 'executive'"
                >
                  NEGÓCIOS
                </button>
                <button
                  class="switch-btn"
                  id="view-technical" role="tab" aria-controls="result-panel"
                  :aria-selected="viewMode === 'technical'" :tabindex="viewMode === 'technical' ? 0 : -1"
                  :class="{ active: viewMode === 'technical' }"
                  @click="viewMode = 'technical'"
                >
                  AUDITORIA TÉCNICA
                </button>
              </div>
            </div>

            <div v-if="viewMode === 'executive'" id="result-panel" class="executive-view" role="tabpanel" aria-labelledby="view-executive">
              <div v-if="simState === 'idle'" class="exec-card exec-idle font-mono">
                <h5 class="exec-state-title">AGUARDANDO EXECUÇÃO DA DEMONSTRAÇÃO</h5>
                <p class="exec-state-desc">
                  Ajuste os parâmetros ao lado e clique em <strong>EXECUTAR DEMONSTRAÇÃO</strong> para inspecionar a resposta estruturada e o payload técnico.
                </p>
                <div class="exec-data-check">
                  <div class="check-item"><span class="cross">•</span> Execução 100% client-side</div>
                  <div class="check-item"><span class="cross">•</span> Saída pronta para inspeção JSON</div>
                  <div class="check-item"><span class="cross">•</span> Sem envio externo de dados</div>
                </div>
              </div>

              <div v-else-if="simState === 'processing'" class="exec-card exec-processing font-mono">
                <div class="processing-spinner"></div>
                <h5 class="exec-state-title">PROCESSANDO DEMONSTRAÇÃO...</h5>
                <p class="exec-state-desc">
                  Gerando resposta demonstrativa no navegador.
                </p>
              </div>

              <div
                v-else-if="simState === 'approved' && lastResult"
                class="exec-card"
                :class="lastResult.approved ? 'exec-approved' : 'exec-refused'"
              >
                <div class="approved-badge-row">
                  <BaseBadge
                    :variant="lastResult.approved ? 'verified' : 'danger'"
                    :pulse="lastResult.approved"
                  >
                    {{ lastResult.approved ? '✓ DEMONSTRAÇÃO CONCLUÍDA' : '✕ CRITÉRIO NÃO ATINGIDO' }}
                  </BaseBadge>
                  <span class="exec-ms font-mono">{{ lastResult.executionMs }} ms</span>
                </div>

                <div class="predicate-outcome">
                  <span class="outcome-label font-mono">RESULTADO:</span>
                  <h5 class="outcome-text" :class="{ danger: !lastResult.approved }">
                    {{ lastResult.headline }}
                  </h5>
                </div>

                <div class="retention-box font-mono">
                  <div v-for="metric in lastResult.metrics" :key="metric.label" class="retention-row">
                    <span class="ret-k">{{ metric.label }}:</span>
                    <span class="ret-v" :class="metric.tone === 'ok' ? 'success' : metric.tone === 'hash' ? 'hash' : ''">{{ metric.value }}</span>
                  </div>
                </div>

                <div class="business-impact">
                  <span class="impact-title font-mono">RESUMO &amp; TRANSPARÊNCIA:</span>
                  <p class="impact-desc">
                    {{ lastResult.summary }} <strong>{{ lastResult.disclaimer }}</strong>
                  </p>
                </div>

                <button class="btn-repeat font-mono" @click="resetSimulator">
                  ↻ SIMULAR OUTRO CENÁRIO
                </button>
              </div>

              <div v-else-if="simState === 'refused'" class="exec-card exec-refused">
                <div class="approved-badge-row">
                  <BaseBadge variant="danger">✕ FLUXO INTERROMPIDO</BaseBadge>
                  <span class="exec-ms font-mono">0 ms</span>
                </div>

                <div class="predicate-outcome">
                  <span class="outcome-label font-mono">STATUS:</span>
                  <h5 class="outcome-text danger">Demonstração cancelada antes da execução.</h5>
                </div>

                <p class="refusal-note">
                  Nenhum processamento adicional foi executado. Você pode ajustar os parâmetros e testar novamente quando quiser.
                </p>

                <button class="btn-repeat font-mono" @click="resetSimulator">
                  ↻ VOLTAR AO ESTADO INICIAL
                </button>
              </div>
            </div>

            <div v-else id="result-panel" class="technical-view" role="tabpanel" aria-labelledby="view-technical">
              <TerminalBox
                title="gdr-ai // showcase-inspector"
                :badge="lastResult ? 'JSON GERADO' : 'AGUARDANDO EXECUÇÃO'"
                :copyable="!!lastResult"
                :copy-text="lastResult ? JSON.stringify(lastResult.payloadPreview, null, 2) : ''"
              >
                <div v-if="!lastResult" class="term-empty font-mono">
                  <p class="term-comment">// Aguardando disparo da demonstração...</p>
                  <p class="term-comment">// Alterne para NEGÓCIOS ou clique em EXECUTAR DEMONSTRAÇÃO.</p>
                  <div class="term-ascii-diagram">
┌─────────────────────────────────────────────────────────┐
│ MODO: demonstração local no navegador                   │
│ EMPRESA: GDR AI SOLUTIONS LTDA                          │
│ P&amp;D LAB: Basalt ID (conceito em desenvolvimento)        │
└─────────────────────────────────────────────────────────┘
                  </div>
                </div>

                <div v-else class="term-live-json font-mono">
                  <pre class="json-pre">{{ JSON.stringify(lastResult.payloadPreview, null, 2) }}</pre>
                  <div class="json-log">
                    <span class="log-label">// AUDIT_TRAIL:</span>
                    <span class="log-content">{{ lastResult.auditLog }}</span>
                  </div>
                </div>
              </TerminalBox>
            </div>
          </div>
        </div>
      </div>

      <!-- Summary Matrix -->
      <div class="comparison-matrix-box">
        <div class="matrix-header">
          <h4 class="matrix-title">Mapa de Entregas e P&amp;D da GDR AI Solutions</h4>
          <span class="matrix-tag font-mono">VISÃO CONSOLIDADORA</span>
        </div>

        <div class="matrix-table-wrap font-mono" tabindex="0" aria-label="Mapa de entregas por frente">
          <table class="matrix-table">
            <thead>
              <tr>
                <th>FRENTE</th>
                <th>O QUE ENTRA</th>
                <th class="success-header">ABORDAGEM GDR AI SOLUTIONS</th>
                <th>ESTADO</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>Soluções com IA</strong></td>
                <td>Atendimentos, documentos e processos internos</td>
                <td class="text-success">Assistentes e automações integrados com validação de schema e fallback.</td>
                <td class="text-pill">Sob demanda</td>
              </tr>
              <tr>
                <td><strong>Tratamento de Dados</strong></td>
                <td>Bases operacionais heterogêneas e dispersas</td>
                <td class="text-success">Coleta, limpeza, análise e minimização conforme a LGPD.</td>
                <td class="text-pill">Sob demanda</td>
              </tr>
              <tr>
                <td><strong>Aplicativos &amp; Hospedagem</strong></td>
                <td>Requisitos de produto móvel e web</td>
                <td class="text-success">Desenvolvimento, publicação na Google Play e operação gerenciada.</td>
                <td class="text-pill">Em operação</td>
              </tr>
              <tr>
                <td><strong>Lab: Basalt ID</strong></td>
                <td>Pesquisa de verificação de atributos com menor exposição</td>
                <td class="text-success">Arquitetura ZKP em estudo para comprovação sem entrega do documento bruto.</td>
                <td class="text-pill">P&amp;D conceitual</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.simulator-section {
  padding: calc(var(--space-16) + var(--space-8)) 0;
  background: var(--bg-canvas);
  border-top: 1px solid var(--border-default);
  border-bottom: 1px solid var(--border-default);
  position: relative;
}

.section-header {
  text-align: center;
  max-width: 820px;
  margin: 0 auto var(--space-12);
}

.header-tag {
  margin-bottom: var(--space-4);
  display: flex;
  justify-content: center;
}

.section-title {
  font-size: clamp(32px, 4.2vw, 54px);
  margin-bottom: var(--space-4);
  color: var(--text-primary);
}

.section-desc {
  font-size: 17px;
  color: var(--text-secondary);
  line-height: 1.6;
}

.scenarios-bar {
  display: flex;
  gap: var(--space-3);
  justify-content: center;
  flex-wrap: wrap;
  margin-bottom: var(--space-10);
}

.scenario-tab {
  background: var(--bg-elevated);
  border: 1px solid var(--border-strong);
  color: var(--text-secondary);
  padding: 10px 18px;
  border-radius: var(--radius-sm);
  font-size: 11.5px;
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  min-height: 44px;
  transition: color var(--transition-fast), background-color var(--transition-fast), border-color var(--transition-fast);
}

.scenario-tab:hover {
  color: var(--text-primary);
  border-color: var(--brand-focus);
  background: rgba(255, 255, 255, 0.04);
}

.scenario-tab.active {
  color: var(--brand-on-bg);
  background: rgba(124, 181, 141, 0.12);
  border-color: var(--brand-on-bg);
  box-shadow: 0 0 16px var(--brand-focus);
}

.tab-index {
  color: var(--state-ok);
  font-weight: 700;
}

.bilateral-stage {
  display: grid;
  grid-template-columns: 1.08fr 0.65fr 1.15fr;
  gap: var(--space-6);
  align-items: stretch;
  margin-bottom: var(--space-16);
}

.stage-column {
  display: flex;
  flex-direction: column;
}

.device-mockup {
  background: var(--bg-sunken);
  border: 2px solid var(--border-strong);
  border-radius: 28px;
  padding: 14px 14px 20px;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.7);
  display: flex;
  flex-direction: column;
  height: 100%;
}

.device-speaker-bar {
  width: 90px;
  height: 5px;
  background: rgba(255, 255, 255, 0.15);
  border-radius: var(--radius-pill);
  margin: 6px auto 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
}

.device-camera {
  position: absolute;
  right: -24px;
  width: 8px;
  height: 8px;
  background: var(--bg-surface);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 50%;
}

.device-screen {
  background: var(--bg-surface);
  border: 1px solid var(--border-default);
  border-radius: 20px;
  padding: 18px;
  flex: 1;
  display: flex;
  flex-direction: column;
}

.enclave-status-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 10px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--border-default);
  margin-bottom: 16px;
}

.enclave-pill {
  display: flex;
  align-items: center;
  gap: 6px;
  color: var(--state-ok);
  letter-spacing: 0.08em;
}

.enclave-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--state-ok);
  box-shadow: 0 0 8px var(--state-ok);
}

.countdown-tag {
  color: var(--state-warn);
}

.vault-prompt {
  display: flex;
  flex-direction: column;
  flex: 1;
}

.prompt-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 8px;
}

.partner-badge {
  font-size: 10px;
  color: var(--brand-on-bg);
  letter-spacing: 0.1em;
}

.prompt-time {
  font-size: 9.5px;
  color: var(--text-secondary);
}

.partner-title {
  font-size: 20px;
  font-weight: 800;
  color: var(--text-primary);
  margin-bottom: 2px;
}

.partner-category {
  font-size: 12px;
  color: var(--text-secondary);
  margin-bottom: 14px;
}

.request-box {
  background: rgba(124, 181, 141, 0.08);
  border: 1px solid rgba(124, 181, 141, 0.25);
  border-radius: var(--radius-sm);
  padding: 10px 14px;
  margin-bottom: 12px;
}

.request-label {
  font-size: 9.5px;
  color: var(--brand-on-bg);
  letter-spacing: 0.06em;
  display: block;
  margin-bottom: 2px;
}

.request-text {
  font-size: 13.5px;
  color: var(--text-primary);
  margin: 0;
}

.scenario-copy {
  font-size: 12.5px;
  color: var(--text-secondary);
  line-height: 1.45;
  margin-bottom: 16px;
}

.local-inputs-container {
  background: rgba(11, 15, 18, 0.78);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-md);
  padding: 12px;
  margin-bottom: 18px;
}

.local-storage-tag {
  font-size: 9px;
  color: var(--state-ok);
  letter-spacing: 0.06em;
  margin-bottom: 8px;
  display: block;
}

.input-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.input-label {
  font-size: 10px;
  color: var(--text-secondary);
}

.vault-input {
  background: var(--bg-field);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm);
  color: var(--text-primary);
  font-size: 13px;
  padding: 8px 12px;
  min-height: 44px;
  outline: none;
  width: 100%;
}

.vault-input:focus {
  border-color: var(--brand-on-bg);
}

.input-hint {
  font-size: 10.5px;
  color: var(--text-secondary);
  line-height: 1.35;
}

.vault-actions {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-top: auto;
  margin-bottom: 12px;
}

.btn-biometric {
  background: var(--brand-fill);
  color: var(--brand-fill-ink);
  border: none;
  border-radius: var(--radius-sm);
  padding: 12px;
  min-height: 44px;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.08em;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  transition: color var(--transition-fast), background-color var(--transition-fast), border-color var(--transition-fast);
  box-shadow: 0 4px 16px var(--brand-focus);
}

.btn-biometric:hover:not(:disabled) {
  background: var(--brand-fill-hover);
  transform: translateY(-1px);
}

.btn-reject {
  background: transparent;
  border: 1px solid var(--border-strong);
  color: var(--text-secondary);
  border-radius: var(--radius-sm);
  padding: 9px;
  font-size: 11px;
  cursor: pointer;
  min-height: 44px;
  transition: color var(--transition-fast), background-color var(--transition-fast), border-color var(--transition-fast);
}

.btn-reject:hover:not(:disabled) {
  background: rgba(168, 66, 50, 0.1);
  color: var(--state-danger);
  border-color: rgba(168, 66, 50, 0.3);
}

.hardware-seal {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  font-size: 9.5px;
  color: var(--text-secondary);
  text-align: center;
}

.tunnel-box {
  background: var(--bg-sunken);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-lg);
  padding: var(--space-6);
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  text-align: center;
  position: relative;
}

.tunnel-node {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.node-tag {
  font-size: 11px;
  font-weight: 700;
  color: var(--text-primary);
}

.node-state {
  font-size: 9.5px;
  color: var(--brand-on-bg);
}

.pipeline-visual {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  width: 100%;
  padding: 20px 0;
}

.pipeline-track {
  width: 2px;
  height: 80px;
  background: linear-gradient(180deg, var(--brand-fill) 0%, rgba(154, 203, 168, 0.2) 100%);
  position: relative;
}

.data-packet {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #FFFFFF;
  box-shadow: 0 0 10px #FFFFFF;
  position: absolute;
  left: -3px;
  top: 0;
}

.data-packet.transmitting {
  animation: transmit 0.8s infinite ease-in-out;
}

@keyframes transmit {
  0% { top: 0; opacity: 1; }
  100% { top: 100%; opacity: 0.2; }
}

.shield-blocker {
  background: rgba(124, 181, 141, 0.08);
  border: 1px dashed rgba(124, 181, 141, 0.45);
  border-radius: var(--radius-sm);
  padding: 8px 12px;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.shield-badge {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  font-size: 11px;
  font-weight: 700;
  color: var(--brand-on-bg);
}

.shield-rule {
  font-size: 9.5px;
  color: var(--text-secondary);
}

.retention-counter {
  background: rgba(154, 203, 168, 0.08);
  border: 1px solid rgba(154, 203, 168, 0.3);
  border-radius: var(--radius-md);
  padding: 14px 16px;
  width: 100%;
}

.retention-num {
  font-size: 24px;
  font-weight: 900;
  color: var(--state-ok);
  display: block;
  letter-spacing: -0.02em;
}

.retention-label {
  font-size: 9.5px;
  color: var(--text-secondary);
  letter-spacing: 0.08em;
}

.tunnel-specs {
  width: 100%;
  background: rgba(255, 255, 255, 0.02);
  border-radius: var(--radius-sm);
  padding: 10px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  text-align: left;
}

.spec-item {
  display: flex;
  justify-content: space-between;
  font-size: 10px;
}

.spec-k {
  color: var(--text-secondary);
}

.spec-v {
  color: var(--text-primary);
}

.partner-panel {
  background: var(--bg-surface);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-lg);
  padding: var(--space-6);
  height: 100%;
  display: flex;
  flex-direction: column;
}

.partner-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-3);
  flex-wrap: wrap;
  border-bottom: 1px solid var(--border-default);
  padding-bottom: 14px;
  margin-bottom: 18px;
}

.partner-label {
  font-size: 10px;
  color: var(--brand-on-bg);
  letter-spacing: 0.08em;
}

.partner-name {
  font-size: 18px;
  font-weight: 800;
  color: var(--text-primary);
  margin: 0;
}

.view-switch {
  display: flex;
  background: var(--bg-field);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm);
  padding: 2px;
}

.switch-btn {
  background: transparent;
  border: none;
  color: var(--text-secondary);
  font-size: 10px;
  padding: 5px 10px;
  border-radius: 4px;
  cursor: pointer;
  min-height: 44px;
  transition: color var(--transition-fast), background-color var(--transition-fast), border-color var(--transition-fast);
}

.switch-btn.active {
  background: var(--bg-elevated);
  color: var(--brand-on-bg);
  font-weight: 700;
}

.exec-card {
  border-radius: var(--radius-md);
  padding: var(--space-6);
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
  flex: 1;
}

.exec-idle {
  background: rgba(255, 255, 255, 0.02);
  border: 1px dashed var(--border-strong);
  align-items: center;
  justify-content: center;
  text-align: center;
}

.exec-state-title {
  font-size: 14px;
  color: var(--text-primary);
  margin: 0;
  letter-spacing: 0.08em;
}

.exec-state-desc {
  font-size: 12.5px;
  color: var(--text-secondary);
  max-width: 340px;
  line-height: 1.5;
}

.exec-data-check {
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 11px;
  color: var(--text-secondary);
  text-align: left;
  background: rgba(7, 10, 12, 0.72);
  padding: 10px 16px;
  border-radius: var(--radius-sm);
  width: 100%;
  max-width: 280px;
}

.cross {
  color: var(--brand-on-bg);
  font-weight: 700;
}

.exec-processing {
  background: rgba(124, 181, 141, 0.05);
  border: 1px solid var(--brand-on-bg);
  align-items: center;
  justify-content: center;
  text-align: center;
}

.processing-spinner {
  width: 36px;
  height: 36px;
  border: 3px solid rgba(124, 181, 141, 0.2);
  border-top-color: var(--brand-on-bg);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.exec-approved {
  background: rgba(154, 203, 168, 0.06);
  border: 1px solid rgba(154, 203, 168, 0.4);
  box-shadow: 0 10px 30px rgba(154, 203, 168, 0.1);
}

.approved-badge-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.exec-ms {
  font-size: 11px;
  color: var(--state-ok);
}

.predicate-outcome {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.outcome-label {
  font-size: 10.5px;
  color: var(--text-secondary);
  letter-spacing: 0.06em;
}

.outcome-text {
  font-size: 18px;
  font-weight: 800;
  color: var(--text-primary);
  margin: 0;
}

.outcome-text.danger {
  color: var(--state-danger);
}

.retention-box {
  background: rgba(11, 15, 18, 0.78);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-sm);
  padding: 12px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.retention-row {
  display: flex;
  justify-content: space-between;
  gap: 8px;
  font-size: 11px;
}

.ret-k {
  color: var(--text-secondary);
}

.ret-v {
  color: var(--text-primary);
  font-weight: 600;
  text-align: right;
}

.ret-v.success {
  color: var(--state-ok);
}

.ret-v.hash {
  color: var(--brand-on-bg);
}

.business-impact {
  background: rgba(255, 255, 255, 0.02);
  border-left: 2px solid var(--brand-on-bg);
  padding: 8px 12px;
}

.impact-title {
  font-size: 10px;
  color: var(--brand-on-bg);
  letter-spacing: 0.08em;
  display: block;
  margin-bottom: 2px;
}

.impact-desc {
  font-size: 12px;
  color: var(--text-secondary);
  line-height: 1.45;
  margin: 0;
}

.btn-repeat {
  background: var(--bg-elevated);
  border: 1px solid var(--border-strong);
  color: var(--text-primary);
  padding: 10px;
  border-radius: var(--radius-sm);
  font-size: 11px;
  cursor: pointer;
  margin-top: auto;
  min-height: 44px;
  transition: color var(--transition-fast), background-color var(--transition-fast), border-color var(--transition-fast);
}

.btn-repeat:hover {
  border-color: var(--brand-on-bg);
}

.exec-refused {
  background: rgba(168, 66, 50, 0.05);
  border: 1px solid rgba(168, 66, 50, 0.35);
}

.refusal-note {
  font-size: 12px;
  color: var(--text-secondary);
  line-height: 1.45;
}

.technical-view {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.term-empty {
  padding: var(--space-4) 0;
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

.term-comment {
  font-size: 12px;
  color: var(--text-secondary);
  margin: 0;
}

.term-ascii-diagram {
  color: var(--brand-on-bg);
  font-size: 11px;
  white-space: pre;
  line-height: 1.25;
  margin-top: 10px;
}

.term-live-json {
  display: flex;
  flex-direction: column;
  gap: 8px;
  font-size: 11.5px;
}

.json-pre {
  margin: 0;
  color: var(--state-ok);
  white-space: pre-wrap;
  word-break: break-word;
  line-height: 1.45;
}

.json-log {
  margin-top: 6px;
  border-top: 1px solid var(--border-default);
  padding-top: 8px;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.log-label {
  font-size: 10px;
  color: var(--text-secondary);
}

.log-content {
  font-size: 11px;
  color: var(--state-ok);
}

.comparison-matrix-box {
  background: var(--bg-surface);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-lg);
  padding: var(--space-8);
  box-shadow: var(--shadow-md);
}

.matrix-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: var(--space-3);
  margin-bottom: var(--space-6);
}

.matrix-title {
  font-size: 20px;
  font-weight: 800;
  color: var(--text-primary);
  margin: 0;
}

.matrix-tag {
  font-size: 11px;
  color: var(--brand-on-bg);
  letter-spacing: 0.1em;
}

.matrix-table-wrap {
  overflow-x: auto;
}

.matrix-table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
  font-size: 12px;
}

.matrix-table th {
  padding: 12px 14px;
  border-bottom: 1px solid var(--border-strong);
  color: var(--text-secondary);
  font-size: 11px;
  letter-spacing: 0.08em;
}

.success-header {
  color: var(--state-ok) !important;
}

.matrix-table td {
  padding: 14px;
  border-bottom: 1px solid var(--border-default);
  line-height: 1.5;
}

.text-success {
  color: var(--state-ok);
  font-weight: 600;
}

.text-pill {
  color: var(--brand-on-bg);
  white-space: nowrap;
}

@media (max-width: 1080px) {
  .bilateral-stage {
    grid-template-columns: 1fr;
    gap: var(--space-8);
  }

  .pipeline-track {
    width: 80px;
    height: 2px;
  }

  .pipeline-visual {
    flex-direction: row;
    justify-content: center;
  }
}
</style>
