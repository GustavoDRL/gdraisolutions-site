export type ShowcaseScenario = 'ai_automation' | 'data_pipeline' | 'apps_delivery' | 'basalt_lab';

export interface ShowcaseRequest {
  scenario: ShowcaseScenario;
  aiDemandType?: 'suporte' | 'triagem_docs' | 'vendas';
  aiChannel?: 'whatsapp' | 'web' | 'erp';
  dataVolume?: number;
  dataMaskingLevel?: 'padrao_lgpd' | 'estrito';
  appPlatform?: 'android' | 'web' | 'hibrido';
  appOfflineSync?: boolean;
  birthDate?: string;
  referenceDate?: string;
}

export interface ShowcaseMetric {
  label: string;
  value: string;
  tone?: 'ok' | 'warn' | 'danger' | 'hash';
}

export interface ShowcaseResult {
  scenario: ShowcaseScenario;
  approved: boolean;
  headline: string;
  summary: string;
  simulacao: true;
  disclaimer: string;
  executionMs: number;
  receiptHash: string;
  metrics: ShowcaseMetric[];
  payloadPreview: Record<string, unknown>;
  auditLog: string;
}

export type ContactTrack = 'b2b_project' | 'b2c_support';

export interface ContactBriefingInput {
  track: ContactTrack;
  name: string;
  email: string;
  company?: string;
  serviceInterest?: string;
  supportTopic?: string;
  notes?: string;
  protocolHash: string;
  createdAt?: string;
}

export interface ContactBriefing {
  protocol: string;
  track: ContactTrack;
  recipientEmail: string;
  subject: string;
  bodyText: string;
  createdAt: string;
  summary: {
    tipo: 'Briefing estruturado GDR AI Solutions (gerado localmente no navegador)';
    protocolo: string;
    canalDestino: string;
    modalidade: string;
    solicitante: string;
    email: string;
    empresa?: string;
    interesse: string;
    observacoes: string;
    geradoEm: string;
  };
}

export const CONTACT_EMAIL = 'contato@gdraisolutions.com.br';

const DEMO_DISCLAIMER =
  'Simulação demonstrativa executada localmente no navegador para ilustrar arquitetura e formatos de entrega.';

const BASALT_DISCLAIMER =
  'Lab Basalt ID (P&D GDR AI Solutions): projeto conceitual em desenvolvimento. Esta simulação avalia localmente no navegador sem prova criptográfica em produção.';

function deterministicHex(seed: string, length = 32): string {
  let h1 = 0x811c9dc5;
  let h2 = 0x9e3779b9;
  for (let i = 0; i < seed.length; i++) {
    const ch = seed.charCodeAt(i);
    h1 ^= ch;
    h1 = Math.imul(h1, 0x01000193);
    h2 ^= ch + i;
    h2 = Math.imul(h2, 0x85ebca6b);
  }
  const partA = (h1 >>> 0).toString(16).padStart(8, '0');
  const partB = (h2 >>> 0).toString(16).padStart(8, '0');
  const combined = `${partA}${partB}`.repeat(Math.ceil(length / 16));
  return `0x${combined.slice(0, length)}`;
}

export function computeAgeYears(birthDate: string, reference = new Date()): number | null {
  const trimmed = birthDate.trim();
  const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(trimmed);
  if (!match) return null;

  const year = Number(match[1]);
  const month = Number(match[2]);
  const day = Number(match[3]);
  if (month < 1 || month > 12 || day < 1 || day > 31) return null;

  const birth = new Date(Date.UTC(year, month - 1, day));
  if (
    birth.getUTCFullYear() !== year ||
    birth.getUTCMonth() !== month - 1 ||
    birth.getUTCDate() !== day
  ) {
    return null;
  }

  const refYear = reference.getUTCFullYear();
  const refMonth = reference.getUTCMonth();
  const refDay = reference.getUTCDate();

  let age = refYear - year;
  if (refMonth < month - 1 || (refMonth === month - 1 && refDay < day)) {
    age--;
  }
  return age;
}

export function runShowcaseScenario(request: ShowcaseRequest): ShowcaseResult {
  const nowIso = request.referenceDate || new Date().toISOString();
  const hash = deterministicHex(`${request.scenario}:${JSON.stringify(request)}`, 24);

  if (request.scenario === 'ai_automation') {
    const demand = request.aiDemandType || 'triagem_docs';
    const channel = request.aiChannel || 'whatsapp';
    const demandLabelMap: Record<NonNullable<ShowcaseRequest['aiDemandType']>, string> = {
      suporte: 'Atendimento e triagem com base de conhecimento',
      triagem_docs: 'Extração e validação estruturada de documentos',
      vendas: 'Qualificação de leads e agenda integrada ao CRM'
    };
    const channelLabelMap: Record<NonNullable<ShowcaseRequest['aiChannel']>, string> = {
      whatsapp: 'WhatsApp Business API',
      web: 'Portal Web / Chat Corporativo',
      erp: 'Webhook / ERP Interno'
    };

    return {
      scenario: 'ai_automation',
      approved: true,
      headline: `Fluxo de IA roteado para ${channelLabelMap[channel]}`,
      summary: `${demandLabelMap[demand]} com saída validada por schema estrito, trilha de logs e fallback humano.`,
      simulacao: true,
      disclaimer: DEMO_DISCLAIMER,
      executionMs: 14,
      receiptHash: hash,
      metrics: [
        { label: 'MODO DE EXECUÇÃO', value: 'AGENTE COM SCHEMA ESTRITO', tone: 'ok' },
        { label: 'CANAL INTEGRADO', value: channelLabelMap[channel], tone: 'ok' },
        { label: 'RECIBO LOCAL', value: `${hash.slice(0, 18)}...`, tone: 'hash' }
      ],
      payloadPreview: {
        engine: 'gdr-ai-orchestrator',
        simulacao: true,
        demandType: demand,
        channel,
        structuredOutput: {
          intent: demand,
          confidenceScore: 0.94,
          requiresHumanHandoff: false
        },
        aviso: DEMO_DISCLAIMER
      },
      auditLog: `[${nowIso}] AI_FLOW_SIMULATED demand=${demand} channel=${channel}`
    };
  }

  if (request.scenario === 'data_pipeline') {
    const volume = Math.max(100, Math.min(1_000_000, Number(request.dataVolume) || 12500));
    const masking = request.dataMaskingLevel || 'padrao_lgpd';
    const isStrict = masking === 'estrito';

    return {
      scenario: 'data_pipeline',
      approved: true,
      headline: `${volume.toLocaleString('pt-BR')} registros higienizados em pipeline`,
      summary: isStrict
        ? 'Identificadores diretos removidos (hash com sal + pseudonimização), mantendo apenas agregados analíticos.'
        : 'Dados normalizados, duplicidades removidas e campos pessoais mascarados conforme LGPD (art. 6º, III).',
      simulacao: true,
      disclaimer: DEMO_DISCLAIMER,
      executionMs: 19,
      receiptHash: hash,
      metrics: [
        { label: 'POLÍTICA APLICADA', value: isStrict ? 'PSEUDONIMIZAÇÃO ESTRITA' : 'MASCARAMENTO LGPD', tone: 'ok' },
        { label: 'CPF / E-MAIL', value: isStrict ? 'SUPRIMIDOS NO EXPORT' : '***.456.***-** · g***@empresa.com', tone: 'ok' },
        { label: 'RECIBO DE LOTE', value: `${hash.slice(0, 18)}...`, tone: 'hash' }
      ],
      payloadPreview: {
        pipeline: 'gdr-etl-sanitizacao',
        simulacao: true,
        recordsProcessed: volume,
        maskingLevel: masking,
        sampleOutput: {
          cpf: isStrict ? '[REDACTED]' : '***.456.789-**',
          email: isStrict ? '[REDACTED]' : 'cl***@dominio.com.br',
          uf: 'SP'
        },
        aviso: DEMO_DISCLAIMER
      },
      auditLog: `[${nowIso}] DATA_PIPELINE_SIMULATED records=${volume} masking=${masking}`
    };
  }

  if (request.scenario === 'apps_delivery') {
    const platform = request.appPlatform || 'android';
    const offline = request.appOfflineSync ?? true;
    const platformLabelMap: Record<NonNullable<ShowcaseRequest['appPlatform']>, string> = {
      android: 'Android Nativo / Google Play',
      web: 'Aplicação Web / PWA',
      hibrido: 'Android + Web Compartilhado'
    };

    return {
      scenario: 'apps_delivery',
      approved: true,
      headline: `Release preparada: ${platformLabelMap[platform]}`,
      summary: offline
        ? 'Inclui persistência local resiliente, política de privacidade publicada e telemetria controlada de falhas.'
        : 'Entrega enxuta com autenticação segura, build assinado e monitoramento de disponibilidade.',
      simulacao: true,
      disclaimer: DEMO_DISCLAIMER,
      executionMs: 11,
      receiptHash: hash,
      metrics: [
        { label: 'ALVO DE PUBLICAÇÃO', value: platformLabelMap[platform], tone: 'ok' },
        { label: 'MODO OFFLINE', value: offline ? 'CACHE LOCAL + SINCRONIZAÇÃO' : 'ONLINE-FIRST', tone: 'ok' },
        { label: 'CONFORMIDADE LOJA', value: 'PRIVACIDADE & METADADOS PRONTOS', tone: 'ok' }
      ],
      payloadPreview: {
        delivery: 'gdr-apps-release-check',
        simulacao: true,
        platform,
        offlineSync: offline,
        checklist: {
          signedBuild: true,
          privacyPolicyUrl: 'https://www.gdraisolutions.com.br/privacidade.html',
          crashMonitoring: true
        },
        aviso: DEMO_DISCLAIMER
      },
      auditLog: `[${nowIso}] APP_RELEASE_SIMULATED platform=${platform} offline=${offline}`
    };
  }

  // basalt_lab
  const refDate = request.referenceDate ? new Date(request.referenceDate) : new Date();
  const age = computeAgeYears(request.birthDate || '', refDate);
  const validBirthDate = age !== null && age >= 0 && age <= 130;
  const approved = validBirthDate && age >= 18;

  return {
    scenario: 'basalt_lab',
    approved,
    headline: !validBirthDate
      ? 'Data de nascimento inválida para avaliação do predicado'
      : approved
        ? 'Predicado atendido: idade >= 18 anos'
        : 'Critério não atingido: idade < 18 anos',
    summary: !validBirthDate
      ? 'Informe uma data válida no formato YYYY-MM-DD para simular a resposta booleana do conceito Basalt ID.'
      : approved
        ? 'No conceito Basalt ID (em P&D), o parceiro receberia apenas a confirmação booleana sem reter CPF ou foto do documento.'
        : 'Mesmo na recusa, o objetivo do protocolo em estudo é informar apenas que o critério não foi atendido, sem expor a data real.',
    simulacao: true,
    disclaimer: BASALT_DISCLAIMER,
    executionMs: 6,
    receiptHash: hash,
    metrics: [
      { label: 'ESTADO DO LAB', value: 'P&D EM DESENVOLVIMENTO (NÃO É PROVA ZKP)', tone: approved ? 'ok' : 'danger' },
      { label: 'DADO BRUTO AO PARCEIRO', value: 'NÃO EXPOSTO NA RESPOSTA CONCEITUAL', tone: 'ok' },
      { label: 'RECIBO DEMO', value: `${hash.slice(0, 18)}...`, tone: 'hash' }
    ],
    payloadPreview: {
      labProject: 'Basalt ID (GDR AI Solutions R&D)',
      simulacao: true,
      predicate: 'age >= 18',
      predicateVerified: approved,
      claimDisclosed: false,
      aviso: BASALT_DISCLAIMER
    },
    auditLog: `[${nowIso}] BASALT_LAB_SIMULATED predicateVerified=${approved}`
  };
}

export function buildContactBriefing(input: ContactBriefingInput): ContactBriefing {
  const createdAt = input.createdAt || new Date().toISOString();
  const cleanHash = input.protocolHash.replace(/^0x/, '').slice(0, 8).toUpperCase() || '00000000';
  const protocol = `GDR-${cleanHash}`;

  const isProject = input.track === 'b2b_project';
  const interest = isProject
    ? (input.serviceInterest || 'Soluções com IA')
    : (input.supportTopic || 'Suporte a aplicativo');
  const notes = input.notes?.trim() || 'Sem observações adicionais.';
  const company = isProject ? (input.company?.trim() || 'Não informada') : undefined;

  const subject = isProject
    ? `[Briefing ${protocol}] ${interest}${input.company?.trim() ? ` — ${input.company.trim()}` : ''}`
    : `[Contato ${protocol}] ${interest} — ${input.name.trim()}`;

  const lines = [
    `Protocolo local: ${protocol}`,
    `Modalidade: ${isProject ? 'Projeto / Empresa' : 'Apps & Suporte'}`,
    `Nome: ${input.name.trim()}`,
    `E-mail: ${input.email.trim()}`,
    ...(company ? [`Empresa: ${company}`] : []),
    `Interesse / Assunto: ${interest}`,
    `Detalhes: ${notes}`,
    `Gerado em: ${createdAt}`
  ];

  return {
    protocol,
    track: input.track,
    recipientEmail: CONTACT_EMAIL,
    subject,
    bodyText: lines.join('\n'),
    createdAt,
    summary: {
      tipo: 'Briefing estruturado GDR AI Solutions (gerado localmente no navegador)',
      protocolo: protocol,
      canalDestino: CONTACT_EMAIL,
      modalidade: isProject ? 'Projeto / Empresa' : 'Apps & Suporte',
      solicitante: input.name.trim(),
      email: input.email.trim(),
      ...(company ? { empresa: company } : {}),
      interesse: interest,
      observacoes: notes,
      geradoEm: createdAt
    }
  };
}

export function buildMailtoUrl(briefing: ContactBriefing): string {
  const params = new URLSearchParams({
    subject: briefing.subject,
    body: briefing.bodyText
  });
  return `mailto:${briefing.recipientEmail}?${params.toString().replace(/\+/g, '%20')}`;
}
