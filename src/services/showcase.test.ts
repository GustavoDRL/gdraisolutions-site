import { describe, expect, it } from 'vitest';
import {
  CONTACT_EMAIL,
  buildContactBriefing,
  buildMailtoUrl,
  computeAgeYears,
  runShowcaseScenario
} from './showcase';

describe('showcase service', () => {
  it('calcula idade em anos UTC corretamente considerando aniversário', () => {
    const ref = new Date('2026-12-11T12:00:00Z');
    expect(computeAgeYears('2000-12-11', ref)).toBe(26);
    expect(computeAgeYears('2000-12-12', ref)).toBe(25);
    expect(computeAgeYears('2012-01-01', ref)).toBe(14);
    expect(computeAgeYears('invalido', ref)).toBeNull();
    expect(computeAgeYears('2001-02-31', ref)).toBeNull();
  });

  it('executa o cenário de IA aplicada com saída estruturada e simulacao=true', () => {
    const res = runShowcaseScenario({
      scenario: 'ai_automation',
      aiDemandType: 'vendas',
      aiChannel: 'erp',
      referenceDate: '2026-12-11T12:00:00Z'
    });
    expect(res.simulacao).toBe(true);
    expect(res.approved).toBe(true);
    expect(res.headline).toContain('ERP');
    expect(res.auditLog).toContain('AI_FLOW_SIMULATED');
  });

  it('executa o cenário de dados com mascaramento LGPD padrão e estrito', () => {
    const std = runShowcaseScenario({
      scenario: 'data_pipeline',
      dataVolume: 5000,
      dataMaskingLevel: 'padrao_lgpd'
    });
    expect(std.approved).toBe(true);
    expect(std.headline).toContain('5.000');

    const strict = runShowcaseScenario({
      scenario: 'data_pipeline',
      dataVolume: 50, // clamped to 100
      dataMaskingLevel: 'estrito'
    });
    expect(strict.headline).toContain('100');
    expect(JSON.stringify(strict.payloadPreview)).toContain('[REDACTED]');
  });

  it('executa o cenário de apps Android & Web', () => {
    const offline = runShowcaseScenario({
      scenario: 'apps_delivery',
      appPlatform: 'hibrido',
      appOfflineSync: true
    });
    expect(offline.approved).toBe(true);
    expect(offline.metrics.some(m => m.value.includes('CACHE LOCAL'))).toBe(true);

    const online = runShowcaseScenario({
      scenario: 'apps_delivery',
      appPlatform: 'web',
      appOfflineSync: false
    });
    expect(online.metrics.some(m => m.value === 'ONLINE-FIRST')).toBe(true);
  });

  it('avalia predicado >=18 no Lab Basalt ID com aprovação, recusa e data inválida', () => {
    const ok = runShowcaseScenario({
      scenario: 'basalt_lab',
      birthDate: '2001-05-12',
      referenceDate: '2026-12-11T12:00:00Z'
    });
    expect(ok.approved).toBe(true);
    expect(ok.disclaimer).toContain('P&D');

    const minor = runShowcaseScenario({
      scenario: 'basalt_lab',
      birthDate: '2012-05-12',
      referenceDate: '2026-12-11T12:00:00Z'
    });
    expect(minor.approved).toBe(false);
    expect(minor.headline).toContain('< 18');

    const invalid = runShowcaseScenario({
      scenario: 'basalt_lab',
      birthDate: '',
      referenceDate: '2026-12-11T12:00:00Z'
    });
    expect(invalid.approved).toBe(false);
    expect(invalid.headline).toContain('inválida');
  });

  it('monta briefing de contato local e URL mailto sem caracteres + no corpo', () => {
    const briefing = buildContactBriefing({
      track: 'b2b_project',
      name: 'Gustavo Lima',
      email: 'gustavo@exemplo.com.br',
      company: 'ACME Ltda',
      serviceInterest: 'Soluções com IA',
      notes: 'Automação de atendimento',
      protocolHash: '0xabcdef1234567890',
      createdAt: '2026-12-11T18:00:00Z'
    });

    expect(briefing.protocol).toBe('GDR-ABCDEF12');
    expect(briefing.recipientEmail).toBe(CONTACT_EMAIL);
    expect(briefing.summary.empresa).toBe('ACME Ltda');

    const mailto = buildMailtoUrl(briefing);
    expect(mailto.startsWith(`mailto:${CONTACT_EMAIL}?`)).toBe(true);
    expect(mailto).not.toContain('+');
    expect(mailto).toContain('GDR-ABCDEF12');
  });

  it('monta briefing para suporte/apps sem exigir empresa', () => {
    const briefing = buildContactBriefing({
      track: 'b2c_support',
      name: 'Mariana',
      email: 'mariana@exemplo.com',
      supportTopic: 'Privacidade / LGPD',
      protocolHash: '0x12345678'
    });
    expect(briefing.summary.empresa).toBeUndefined();
    expect(briefing.subject).toContain('Privacidade');
  });
});
