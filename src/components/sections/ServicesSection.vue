<script setup lang="ts">
import {
  IconAiSolutions,
  IconDataEngineering,
  IconMobileApps,
  IconCloudHosting
} from '../icons';

const services = [
  {
    id: '01',
    title: 'Soluções com IA',
    subtitle: 'Automação & Agentes',
    description: 'Assistentes, agentes e fluxos com inteligência artificial integrados aos sistemas da sua empresa para automatizar processos e gerar resultados.',
    tag: 'AUTOMAÇÃO APLICADA'
  },
  {
    id: '02',
    title: 'Tratamento de Dados',
    subtitle: 'Pipelines & Análise',
    description: 'Coleta, organização, limpeza e análise de dados para decisões mais seguras, com minimização e governança desde o desenho.',
    tag: 'GOVERNANÇA LGPD'
  },
  {
    id: '03',
    title: 'Aplicativos',
    subtitle: 'Android & Web',
    description: 'Apps para Android e web construídos de ponta a ponta — do protótipo validado à publicação na Google Play e operação contínua.',
    tag: 'DO PROTÓTIPO À LOJA'
  },
  {
    id: '04',
    title: 'Hospedagem e Serviços',
    subtitle: 'Cloud & Operação',
    description: 'Provedor de serviços de aplicação, APIs e hospedagem na internet com monitoramento, backups e manutenção técnica acompanhada.',
    tag: 'OPERAÇÃO GERENCIADA'
  }
];
</script>

<template>
  <section id="servicos" class="pillars-section">
    <div class="container">
      <div class="section-header">
        <h2 class="section-title decode-on-scroll">
          O Que Construímos
        </h2>
        <p class="section-desc decode-on-scroll">
          Engenharia prática de software, inteligência artificial e dados — projetada para operar com clareza, privacidade e responsabilidade técnica.
        </p>
      </div>

      <div class="pillars-grid">
        <div
          v-for="service in services"
          :key="service.id"
          class="pillar-card"
        >
          <div class="card-header">
            <span class="card-id font-mono">[{{ service.id }}]</span>
            <span class="card-tag font-mono">{{ service.tag }}</span>
          </div>

          <div class="card-visual">
            <IconAiSolutions v-if="service.id === '01'" class="pillar-icon" :size="44" />
            <IconDataEngineering v-else-if="service.id === '02'" class="pillar-icon" :size="44" />
            <IconMobileApps v-else-if="service.id === '03'" class="pillar-icon" :size="44" />
            <IconCloudHosting v-else-if="service.id === '04'" class="pillar-icon" :size="44" />
          </div>

          <h3 class="pillar-title decode-on-scroll">{{ service.title }}</h3>
          <h4 class="pillar-subtitle font-mono decode-on-scroll">{{ service.subtitle }}</h4>
          <p class="pillar-desc">{{ service.description }}</p>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.pillars-section {
  padding: calc(var(--space-16) + var(--space-8)) 0;
  background: var(--bg-canvas);
  position: relative;
}

.section-header {
  text-align: center;
  max-width: 760px;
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

.pillars-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: var(--space-6);
}

.pillar-card {
  background: var(--bg-surface);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-lg);
  padding: var(--space-8);
  display: flex;
  flex-direction: column;
  transition: background-color var(--transition-normal), border-color var(--transition-normal), box-shadow var(--transition-normal), transform var(--transition-normal);
  position: relative;
  overflow: hidden;
}

.pillar-card:hover {
  border-color: var(--brand-on-bg);
  box-shadow: 0 12px 36px rgba(0, 0, 0, 0.6), 0 0 20px var(--brand-focus);
  transform: translateY(-3px);
}

.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: var(--space-6);
}

.card-id {
  font-size: 14px;
  font-weight: 700;
  color: var(--brand-on-bg);
}

.card-tag {
  font-size: 10px;
  color: var(--text-secondary);
  letter-spacing: 0.12em;
}

.card-visual {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 58px;
  height: 58px;
  border-radius: var(--radius-lg);
  background: rgba(124, 181, 141, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.06);
  color: var(--text-primary);
  margin-bottom: var(--space-6);
  transition: background-color var(--transition-normal), border-color var(--transition-normal), box-shadow var(--transition-normal), transform var(--transition-normal);
}

.pillar-card:hover .card-visual {
  color: var(--brand-on-bg);
  background: rgba(124, 181, 141, 0.14);
  border-color: rgba(124, 181, 141, 0.4);
  box-shadow: 0 0 20px rgba(124, 181, 141, 0.25);
  transform: translateY(-2px);
}

.pillar-icon {
  width: 36px;
  height: 36px;
  flex-shrink: 0;
}

.pillar-title {
  font-size: 20px;
  font-weight: 700;
  margin-bottom: var(--space-2);
  color: var(--text-primary);
}

.pillar-subtitle {
  font-size: 12px;
  color: var(--state-ok);
  letter-spacing: 0.04em;
  margin-bottom: var(--space-4);
}

.pillar-desc {
  font-size: 14px;
  color: var(--text-secondary);
  line-height: 1.6;
}
</style>
