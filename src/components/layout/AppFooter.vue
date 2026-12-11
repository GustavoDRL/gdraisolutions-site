<script setup lang="ts">
import BrandLogo from '../common/BrandLogo.vue';

const currentYear = new Date().getFullYear();
</script>

<template>
  <footer class="app-footer">
    <div class="container footer-inner">
      <div class="footer-top">
        <div class="footer-brand-col">
          <BrandLogo size="md" theme="dark" show-tagline />
          <p class="brand-desc">
            Empresa brasileira sediada em Santo André (SP), dedicada ao desenvolvimento de soluções com inteligência artificial, tratamento de dados, aplicativos Android e web e serviços de hospedagem.
          </p>
          <div class="legal-badge font-mono">
            <span>CNPJ 60.755.777/0001-98 · CONFORMIDADE LGPD</span>
          </div>
        </div>

        <div class="footer-links-grid">
          <div class="footer-col">
            <h3 class="col-title font-mono">SOLUÇÕES</h3>
            <ul class="col-links">
              <li><a href="#servicos">Soluções com IA</a></li>
              <li><a href="#servicos">Tratamento de Dados</a></li>
              <li><a href="#servicos">Aplicativos Android e Web</a></li>
              <li><a href="#servicos">Hospedagem e Serviços</a></li>
            </ul>
          </div>

          <div class="footer-col">
            <h3 class="col-title font-mono">ENGENHARIA &amp; LAB</h3>
            <ul class="col-links">
              <li><a href="#showcase">Showcase Interativo</a></li>
              <li><a href="#diferenciais">Diferenciais Técnicos</a></li>
              <li><a href="#arquitetura">Arquitetura &amp; Stack</a></li>
              <li><a href="#showcase">Lab P&amp;D: Basalt ID</a></li>
            </ul>
          </div>

          <div class="footer-col">
            <h3 class="col-title font-mono">INSTITUCIONAL</h3>
            <ul class="col-links">
              <li><a href="#contato">Fale Conosco</a></li>
              <li><a href="mailto:contato@gdraisolutions.com.br">contato@gdraisolutions.com.br</a></li>
              <li><a href="/privacidade.html">Política de Privacidade</a></li>
            </ul>
          </div>
        </div>
      </div>

      <div class="footer-bottom">
        <div class="security-claim font-mono">
          <span class="claim-dot" aria-hidden="true"></span>
          <span>OPERAÇÃO ATIVA · SANTO ANDRÉ, SP — BRASIL</span>
        </div>

        <div class="copyright font-mono">
          © {{ currentYear }} GDR AI SOLUTIONS LTDA · CNPJ 60.755.777/0001-98
        </div>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.app-footer {
  background: var(--bg-sunken);
  border-top: 1px solid var(--border-default);
  padding: var(--space-16) 0 var(--space-8);
  position: relative;
}

.col-links a {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
}

.footer-inner {
  display: flex;
  flex-direction: column;
  gap: var(--space-12);
}

.footer-top {
  display: grid;
  grid-template-columns: 1.3fr 2fr;
  gap: var(--space-12);
}

.footer-brand-col {
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
  max-width: 420px;
}

.brand-desc {
  font-size: 14px;
  line-height: 1.6;
  color: var(--text-secondary);
}

.legal-badge {
  font-size: 10.5px;
  color: var(--brand-on-bg);
  background: rgba(124, 181, 141, 0.08);
  border: 1px solid rgba(124, 181, 141, 0.25);
  padding: 6px 12px;
  border-radius: var(--radius-xs);
  width: fit-content;
}

.footer-links-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: var(--space-8);
}

.footer-col {
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
}

.col-title {
  font-size: 11px;
  letter-spacing: 0.14em;
  color: var(--text-secondary);
  font-weight: 700;
}

.col-links {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

.col-links a {
  font-size: 13.5px;
  color: var(--text-secondary);
  transition: color var(--transition-fast);
  word-break: break-word;
}

.col-links a:hover {
  color: var(--brand-on-bg);
}

.footer-bottom {
  border-top: 1px solid var(--border-default);
  padding-top: var(--space-6);
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: var(--space-4);
  font-size: 12px;
}

.security-claim {
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--state-ok);
  font-size: 11px;
}

.claim-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: var(--state-ok);
  box-shadow: 0 0 8px var(--state-ok);
}

.copyright {
  color: var(--text-secondary);
}

@media (max-width: 900px) {
  .footer-top {
    grid-template-columns: 1fr;
    gap: var(--space-8);
  }
  .footer-links-grid {
    grid-template-columns: 1fr 1fr;
    gap: var(--space-6);
  }
}

@media (max-width: 600px) {
  .footer-links-grid {
    grid-template-columns: 1fr;
  }
}
</style>
