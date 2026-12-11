<script setup lang="ts">
import { computed, ref } from 'vue';
import TerminalBox from '../common/TerminalBox.vue';
import BaseBadge from '../common/BaseBadge.vue';

type SnippetKey = 'ai' | 'data' | 'basalt';
const activeSnippet = ref<SnippetKey>('ai');
const snippetOrder = ['ai', 'data', 'basalt'] as const;

function onSnippetKeydown(event: KeyboardEvent) {
  if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
  event.preventDefault();
  const current = snippetOrder.indexOf(activeSnippet.value);
  const next = event.key === 'Home' ? 0 : event.key === 'End' ? snippetOrder.length - 1 :
    (current + (event.key === 'ArrowRight' ? 1 : -1) + snippetOrder.length) % snippetOrder.length;
  activeSnippet.value = snippetOrder[next];
  document.getElementById(`snippet-${snippetOrder[next]}`)?.focus();
}

const snippets: Record<SnippetKey, { title: string; badge: string; code: string }> = {
  ai: {
    title: 'ai-orchestrator.ts',
    badge: 'TYPESCRIPT',
    code: [
      '// Exemplo de contrato tipado para automação com IA',
      'export interface TriagemSolicitacao {',
      '  canal: "whatsapp" | "web" | "erp";',
      '  intencao: "suporte" | "triagem_docs" | "vendas";',
      '  confianca: number;',
      '  encaminharHumano: boolean;',
      '}',
      '',
      'export async function processarAtendimento(entrada: string): Promise<TriagemSolicitacao> {',
      '  const resposta = await aiClient.classify({ entrada, schema: "TriagemSolicitacao" });',
      '  if (resposta.confianca < 0.8) {',
      '    return { ...resposta, encaminharHumano: true };',
      '  }',
      '  return resposta;',
      '}'
    ].join('\n')
  },
  data: {
    title: 'pipeline-lgpd.sql',
    badge: 'DATA // LGPD',
    code: [
      '-- Pipeline de minimização e tratamento para camada analítica',
      'INSERT INTO analytics.eventos_operacao (',
      '  evento_id,',
      '  uf,',
      '  categoria_servico,',
      '  email_mascarado,',
      '  criado_em',
      ')',
      'SELECT',
      '  id,',
      '  uf,',
      '  categoria_servico,',
      "  CONCAT(LEFT(email, 2), '***@', SPLIT_PART(email, '@', 2)),",
      '  criado_em',
      'FROM staging.solicitacoes_validas;'
    ].join('\n')
  },
  basalt: {
    title: 'basalt-id-lab-conceito.ts',
    badge: 'P&D // CONCEITO',
    code: [
      '// Laboratório de P&D: Basalt ID (projeto conceitual em desenvolvimento)',
      '// Objetivo do desenho: responder predicados sem trafegar documento bruto.',
      'export interface PredicateConcept {',
      '  predicate: "age_ge_18";',
      '  requesterDid: string;',
      '}',
      '',
      'export interface PredicateOutcome {',
      '  predicateVerified: boolean;',
      '  claimDisclosed: false;',
      '  note: "Arquitetura criptográfica em estudo pela GDR AI Solutions";',
      '}'
    ].join('\n')
  }
};

const currentSnippet = computed(() => snippets[activeSnippet.value]);
</script>

<template>
  <section id="arquitetura" class="dev-section">
    <div class="container">
      <div class="section-header">
        <h2 class="section-title decode-on-scroll">
          Sobre a Empresa &amp; Arquitetura Técnica
        </h2>
        <p class="section-desc decode-on-scroll">
          A GDR AI Solutions é uma empresa brasileira, sediada em Santo André (SP), dedicada a criar soluções de inteligência artificial, dados e aplicativos para empresas e pessoas.
        </p>
      </div>

      <div class="dev-grid">
        <div class="dev-info">
          <div class="badge-row">
            <BaseBadge variant="verified">SANTO ANDRÉ · SP</BaseBadge>
            <BaseBadge variant="zkp">IA · DADOS · APPS</BaseBadge>
          </div>

          <h3 class="info-title">Engenharia sob medida, do protótipo à operação</h3>
          <p class="info-p">
            Combinamos desenvolvimento de software, modelos de inteligência artificial, engenharia de dados e publicação de aplicativos móveis e web, além de manter linhas próprias de pesquisa e desenvolvimento como o <strong>Basalt ID</strong>.
          </p>

          <ul class="info-bullets font-mono">
            <li><span>[01]</span> Contratos tipados e automações de IA com validação estruturada</li>
            <li><span>[02]</span> Pipelines de dados orientados à minimização e à LGPD</li>
            <li><span>[03]</span> Aplicativos Android e Web prontos para publicação em loja</li>
            <li><span>[04]</span> Infraestrutura, hospedagem e acompanhamento contínuo</li>
          </ul>

          <div class="info-cta">
            <a href="#contato" class="dev-cta-link font-mono">
              INICIAR CONVERSA SOBRE SEU PROJETO &gt;&gt;
            </a>
          </div>
        </div>

        <div class="dev-code">
          <div class="snippet-switcher" role="tablist" aria-label="Exemplos de arquitetura" @keydown="onSnippetKeydown">
            <button
              class="switch-btn font-mono"
              id="snippet-ai" role="tab" aria-controls="snippet-panel"
              :aria-selected="activeSnippet === 'ai'" :tabindex="activeSnippet === 'ai' ? 0 : -1"
              :class="{ active: activeSnippet === 'ai' }"
              @click="activeSnippet = 'ai'"
            >
              IA &amp; API (TS)
            </button>
            <button
              class="switch-btn font-mono"
              id="snippet-data" role="tab" aria-controls="snippet-panel"
              :aria-selected="activeSnippet === 'data'" :tabindex="activeSnippet === 'data' ? 0 : -1"
              :class="{ active: activeSnippet === 'data' }"
              @click="activeSnippet = 'data'"
            >
              DADOS &amp; LGPD
            </button>
            <button
              class="switch-btn font-mono"
              id="snippet-basalt" role="tab" aria-controls="snippet-panel"
              :aria-selected="activeSnippet === 'basalt'" :tabindex="activeSnippet === 'basalt' ? 0 : -1"
              :class="{ active: activeSnippet === 'basalt' }"
              @click="activeSnippet = 'basalt'"
            >
              BASALT ID (LAB)
            </button>
          </div>

          <div id="snippet-panel" role="tabpanel" :aria-labelledby="`snippet-${activeSnippet}`">
            <TerminalBox
              :title="currentSnippet.title"
              copyable
              :copy-text="currentSnippet.code"
              :badge="currentSnippet.badge"
            >
              <pre class="code-pre"><code>{{ currentSnippet.code }}</code></pre>
            </TerminalBox>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.dev-section {
  padding: calc(var(--space-16) + var(--space-8)) 0;
  background: var(--bg-canvas);
  position: relative;
}

.section-header {
  text-align: center;
  max-width: 780px;
  margin: 0 auto var(--space-16);
}

.section-title {
  font-size: clamp(32px, 4.2vw, 52px);
  margin-bottom: var(--space-4);
}

.section-desc {
  font-size: 17px;
  color: var(--text-secondary);
  line-height: 1.6;
}

.dev-grid {
  display: grid;
  grid-template-columns: 1fr 1.3fr;
  gap: var(--space-12);
  align-items: center;
}

.dev-info {
  display: flex;
  flex-direction: column;
  gap: var(--space-5);
  min-width: 0;
}

.badge-row {
  display: flex;
  gap: var(--space-2);
  flex-wrap: wrap;
}

.info-title {
  font-size: 26px;
  line-height: 1.25;
}

.info-p {
  font-size: 15px;
  color: var(--text-secondary);
  line-height: 1.6;
}

.info-bullets {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
  font-size: 12.5px;
  color: var(--text-primary);
}

.info-bullets span {
  color: var(--brand-on-bg);
  font-weight: 700;
  margin-right: 6px;
}

.dev-cta-link {
  display: inline-block;
  font-size: 13px;
  font-weight: 700;
  color: var(--brand-on-bg);
  padding: 12px 0;
  min-height: 44px;
  border-bottom: 2px solid var(--brand-on-bg);
  transition: color var(--transition-fast), border-color var(--transition-fast), transform var(--transition-fast);
  letter-spacing: 0.06em;
}

.dev-cta-link:hover {
  color: var(--state-ok);
  border-color: var(--state-ok);
  transform: translateX(6px);
}

.dev-code {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
  min-width: 0;
}

.snippet-switcher {
  display: flex;
  gap: var(--space-2);
  flex-wrap: wrap;
}

.switch-btn {
  font-size: 11px;
  padding: 9px 14px;
  min-height: 44px;
  border-radius: var(--radius-sm);
  background: var(--bg-surface);
  border: 1px solid var(--border-strong);
  color: var(--text-secondary);
  transition: color var(--transition-fast), background-color var(--transition-fast), border-color var(--transition-fast);
}

.switch-btn.active {
  background: var(--bg-elevated);
  color: var(--brand-on-bg);
  border-color: var(--brand-on-bg);
}

.code-pre {
  margin: 0;
  font-family: var(--font-mono);
  font-size: 12.5px;
  line-height: 1.55;
  color: var(--text-primary);
  white-space: pre-wrap;
  word-break: break-word;
}

@media (max-width: 960px) {
  .dev-grid {
    grid-template-columns: minmax(0, 1fr);
  }
}
</style>
