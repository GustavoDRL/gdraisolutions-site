<script setup lang="ts">
const comparisons = [
  {
    criterion: 'Inteligência Artificial Aplicada',
    generic: 'Prompts soltos em interfaces genéricas sem integração, validação de saída nem controle de custo.',
    gdr: 'Fluxos e assistentes conectados aos dados da sua operação, com schemas tipados, fallback e trilha de auditoria.'
  },
  {
    criterion: 'Tratamento e Governança de Dados',
    generic: 'Planilhas manuais, duplicidades e exposição desnecessária de dados pessoais em múltiplos locais.',
    gdr: 'Pipelines estruturados com limpeza, padronização e minimização de dados pessoais desde o desenho (LGPD).'
  },
  {
    criterion: 'Entrega de Aplicativos',
    generic: 'Protótipos desconectados que param antes dos requisitos reais de loja, desempenho e manutenção.',
    gdr: 'Ciclo completo até produção e Google Play, incluindo política de privacidade, build assinado e telemetria.'
  },
  {
    criterion: 'Arquitetura e Transparência',
    generic: 'Caixas-pretas proprietárias difíceis de auditar, evoluir ou migrar quando o negócio cresce.',
    gdr: 'Código limpo, contratos de API explícitos, documentação clara e separação objetiva entre o que está pronto e o que é P&D.'
  },
  {
    criterion: 'Hospedagem e Continuidade',
    generic: 'Deploy pontual sem monitoramento, rotina de cópia de segurança nem responsável técnico direto.',
    gdr: 'Serviços de aplicação e hospedagem acompanhados de perto, com foco em disponibilidade e suporte direto.'
  }
];
</script>

<template>
  <section id="diferenciais" class="comparison-section">
    <div class="container">
      <div class="section-header">
        <h2 class="section-title decode-on-scroll">
          Soluções Genéricas vs Engenharia GDR AI
        </h2>
        <p class="section-desc decode-on-scroll">
          Compare entregas improvisadas com a forma como estruturamos IA, dados, aplicativos e hospedagem na GDR AI Solutions.
        </p>
      </div>

      <div class="comparison-table-wrap">
        <div class="table-header">
          <div class="col-crit font-mono">CRITÉRIO TÉCNICO</div>
          <div class="col-trad font-mono">ABORDAGEM GENÉRICA</div>
          <div class="col-digi font-mono">GDR AI SOLUTIONS</div>
        </div>

        <div
          v-for="(row, idx) in comparisons"
          :key="idx"
          class="table-row"
        >
          <div class="col-crit">
            <span class="criterion-name">{{ row.criterion }}</span>
          </div>

          <div class="col-trad">
            <span class="cross-tag font-mono">[RISCO]</span>
            <span class="text">{{ row.generic }}</span>
          </div>

          <div class="col-digi">
            <span class="check-tag font-mono">[PADRÃO]</span>
            <span class="text">{{ row.gdr }}</span>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.comparison-section {
  padding: calc(var(--space-16) + var(--space-8)) 0;
  background: var(--bg-canvas);
  border-top: 1px solid var(--border-default);
  border-bottom: 1px solid var(--border-default);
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

.comparison-table-wrap {
  background: var(--bg-surface);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-lg);
  overflow: hidden;
  box-shadow: var(--shadow-lg);
}

.table-header {
  display: grid;
  grid-template-columns: 1fr 1.2fr 1.2fr;
  background: var(--bg-sunken);
  border-bottom: 1px solid var(--border-default);
  padding: 16px 24px;
  font-size: 11px;
  letter-spacing: 0.12em;
  font-weight: 700;
}

.col-crit {
  color: var(--text-secondary);
}

.col-trad {
  color: var(--state-danger);
}

.col-digi {
  color: var(--brand-on-bg);
}

.table-row {
  display: grid;
  grid-template-columns: 1fr 1.2fr 1.2fr;
  padding: 20px 24px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.04);
  align-items: center;
  gap: var(--space-4);
  transition: background var(--transition-fast);
}

.table-row:hover {
  background: rgba(255, 255, 255, 0.02);
}

.table-row:last-child {
  border-bottom: none;
}

.criterion-name {
  font-weight: 600;
  font-size: 15px;
  color: var(--text-primary);
}

.col-trad .text {
  font-size: 13.5px;
  color: var(--text-secondary);
  line-height: 1.5;
}

.cross-tag {
  display: inline-block;
  font-size: 9.5px;
  color: var(--state-danger);
  background: var(--state-danger-bg);
  border: 1px solid rgba(168, 66, 50, 0.3);
  padding: 2px 6px;
  border-radius: var(--radius-xs);
  margin-right: 8px;
  font-weight: 700;
}

.col-digi .text {
  font-size: 13.5px;
  color: var(--text-primary);
  line-height: 1.5;
  font-weight: 500;
}

.check-tag {
  display: inline-block;
  font-size: 9.5px;
  color: var(--state-ok);
  background: var(--brand-tint);
  border: 1px solid rgba(154, 203, 168, 0.3);
  padding: 2px 6px;
  border-radius: var(--radius-xs);
  margin-right: 8px;
  font-weight: 700;
}

@media (max-width: 900px) {
  .table-header {
    display: none;
  }
  .table-row {
    grid-template-columns: 1fr;
    gap: var(--space-3);
    padding: 16px;
  }
}
</style>
