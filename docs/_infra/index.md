---
layout: page
title: Infraestrutura — Índice Canônico
---

<style scoped>
.VPPage { padding: 0 !important; }

.infra-page {
  max-width: 1100px;
  margin: 0 auto;
  padding: 32px 24px 48px;
  background:
    radial-gradient(1400px 600px at -10% -20%, #e8f0f6 0%, transparent 60%),
    radial-gradient(1200px 500px at 110% 0%, #ebf7f1 0%, transparent 60%),
    #F6F4EF;
  min-height: calc(100vh - 64px);
}
.dark .infra-page { background: var(--vp-c-bg); }

.frame {
  background: rgba(255,255,255,0.92);
  border: 1px solid rgba(13,38,76,.06);
  border-radius: 18px;
  box-shadow: 0 10px 28px rgba(13,38,76,.14);
  padding: clamp(18px, 4vw, 28px);
  margin-bottom: 24px;
}
.dark .frame { background: var(--vp-c-bg-soft); border-color: var(--vp-c-divider); box-shadow: none; }

.hero-section h1 {
  margin: 0 0 6px;
  font-size: clamp(1.6rem, 2.3vw + 1rem, 2rem);
  color: #196396;
  border: none;
}
.dark .hero-section h1 { color: #5da9e0; }
.hero-section .subtitle { font-size: 0.95rem; margin-top: 8px; line-height: 1.6; color: #5b6470; }
.hero-section .version { font-size: 0.82rem; color: #94a3b8; margin-top: 6px; }

.section-title {
  margin: 0 0 12px;
  color: #2d3445;
  font-size: clamp(1.15rem, 1.1vw + 0.9rem, 1.35rem);
  border: none;
}
.dark .section-title { color: var(--vp-c-text-1); }
.section-desc { color: #5b6470; font-size: 0.92rem; margin-bottom: 16px; line-height: 1.6; }

.subsection-title {
  margin: 20px 0 8px;
  color: #196396;
  font-size: 1.05rem;
  border: none;
  font-weight: 700;
}
.dark .subsection-title { color: #5da9e0; }

.infra-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.88rem;
  margin-bottom: 16px;
}
.infra-table th {
  background: #f1f5f9;
  color: #2d3445;
  font-weight: 700;
  text-align: left;
  padding: 10px 12px;
  border-bottom: 2px solid #e2e8f0;
}
.dark .infra-table th { background: #1e2430; color: #e2e8f0; border-color: #334155; }
.infra-table td {
  padding: 8px 12px;
  border-bottom: 1px solid #e2e8f0;
  color: #374151;
  vertical-align: top;
}
.dark .infra-table td { border-color: #334155; color: #d1d5db; }
.infra-table tr:last-child td { border-bottom: none; }
.infra-table code { font-size: 0.82rem; background: #f1f5f9; padding: 2px 6px; border-radius: 4px; }
.dark .infra-table code { background: #1e2430; }

.resource-grid {
  display: grid;
  gap: 14px;
  grid-template-columns: 1fr;
}
@media (min-width: 760px) { .resource-grid { grid-template-columns: 1fr 1fr; } }
@media (min-width: 960px) { .resource-grid.tri { grid-template-columns: 1fr 1fr 1fr; } }

.resource-btn {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  background: linear-gradient(180deg, #1d6fa0, #195f86);
  color: #fff !important;
  border-radius: 14px;
  padding: 16px 18px;
  text-decoration: none !important;
  box-shadow: 0 4px 12px rgba(13,38,76,.10);
  border: 1px solid rgba(0,0,0,.06);
  transition: transform .18s ease, box-shadow .18s ease;
  font-weight: 700;
  font-size: 0.95rem;
}
.resource-btn:hover { transform: translateY(-2px); box-shadow: 0 12px 28px rgba(13,38,76,.20); }
.resource-btn::after { content: '>'; font-weight: 700; font-size: 1.4rem; opacity: 0.9; }

.resource-btn.secondary {
  background: linear-gradient(180deg, #eef4fa, #e6eef7);
  color: #1b2a3a !important;
}
.dark .resource-btn.secondary { background: linear-gradient(180deg, #2a3040, #1e2430); color: #ddd !important; }

.resource-btn.axia { background: linear-gradient(180deg, #1d6fa0, #196396); }
.resource-btn.medvalor { background: linear-gradient(180deg, #ea580c, #c2410c); }
.resource-btn.thera { background: linear-gradient(180deg, #8B7CB5, #6B5B95); }
.resource-btn.dark-btn { background: linear-gradient(180deg, #334155, #1e293b); }

.empresa-block { margin-top: 28px; padding-top: 20px; border-top: 1px solid rgba(0,0,0,.08); }
.dark .empresa-block { border-color: var(--vp-c-divider); }
.empresa-header { display: flex; align-items: center; gap: 12px; margin-bottom: 16px; }
.empresa-header img { height: 32px; width: auto; }
.empresa-header h4 { margin: 0; font-size: 1.05rem; color: #2d3445; border: none; }
.dark .empresa-header h4 { color: var(--vp-c-text-1); }

.copy-bar {
  position: fixed;
  top: 72px;
  right: 24px;
  z-index: 20;
}
.copy-bar-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 8px 16px;
  border-radius: 8px;
  background: #f3f4f6;
  color: #374151;
  border: 1px solid #d1d5db;
  cursor: pointer;
  font-weight: 600;
  font-size: 0.85rem;
  transition: all .2s ease;
  font-family: inherit;
  line-height: 1.2;
}
.copy-bar-btn:hover { background: #e5e7eb; color: #111827; border-color: #9ca3af; }
.copy-bar-btn.copied { background: #d1fae5; color: #065f46; border-color: #6ee7b7; }
.dark .copy-bar-btn { background: #1f2937; color: #d1d5db; border-color: #4b5563; }
.dark .copy-bar-btn:hover { background: #374151; color: #f3f4f6; border-color: #6b7280; }
.dark .copy-bar-btn.copied { background: #064e3b; color: #6ee7b7; border-color: #065f46; }

.page-footer {
  background: #fff;
  border: 1px solid rgba(0,0,0,.06);
  border-radius: 14px;
  box-shadow: 0 4px 12px rgba(13,38,76,.10);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  padding: 16px;
  text-align: center;
}
.dark .page-footer { background: var(--vp-c-bg-soft); border-color: var(--vp-c-divider); box-shadow: none; }
.page-footer .small { font-size: 0.85rem; color: #5b6470; }

.dark .hero-section .subtitle,
.dark .section-desc,
.dark .page-footer .small {
  color: var(--vp-c-text-2);
}
</style>

<div class="infra-page">

<!-- HERO -->
<div class="frame hero-section">
<h1>Infraestrutura do Ecossistema Grupo CSV</h1>
<p class="subtitle">
<strong>Índice canônico da infraestrutura documentada</strong> do Grupo CSV.
      Consolida os componentes verificados e aponta para as páginas técnicas que registram contratos,
      estado de entrega e fontes primárias. Não substitui a verificação do runtime antes de uma operação.
</p>
<p class="version" id="page-version">Base histórica do inventário: 7 de outubro de 2026 — NFS-e AxiaCare v3.2 com emissão controlada em produção</p>
<p class="section-desc"><strong>Atualização Fiscal de 31 de Outubro de 2026:</strong> API NFS-e 4.0.0, autenticação 4.2.0, MCP e emissor privado publicados; migrações fiscais <code>0004</code> a <code>0009</code> aplicadas. A emissão v2 permanece desabilitada, com AxiaCare, TheraTech e MedValor em <code>pending_configuration</code>. Legado preservado e nenhuma operação fiscal real realizada nesta publicação. A nova <a href="https://hub.grupocsv.com/grupo-csv/nfse/">área NFS-e Grupo CSV</a> foi publicada no GitHub Pages e teve seus arquivos conferidos; o <a href="https://nfse-mcp.grupocsv.com/mcp">endpoint MCP</a> está publicado. Consulte o <a href="/_infra/manuais/nfse-grupo-csv">manual e as condições de ativação</a>. Esta nota atualiza somente a frente fiscal.</p>
</div>

<div class="copy-bar">
<button class="copy-bar-btn" id="copy-md-btn">
<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
Copiar página
</button>
</div>

<!-- 1. PRODUTOS DIGITAIS -->
<div class="frame">
<h2 class="section-title">1. Produtos Digitais</h2>
<p class="section-desc">Ferramentas e plataformas próprias do ecossistema, cada uma com documentação individual.</p>
<table class="infra-table">
<thead><tr><th>Produto</th><th>Função</th><th>URL</th><th>Hospedagem</th></tr></thead>
<tbody>
<tr><td><strong>Compass™</strong></td><td>Publicações estratégicas (documentos técnicos)</td><td><a href="https://hub.grupocsv.com/compass/">hub.grupocsv.com/compass/</a></td><td>GitHub Pages (VitePress)</td></tr>
<tr><td><strong>Signal™</strong></td><td>Boletim semanal de inteligência</td><td><a href="https://hub.grupocsv.com/signal/">hub.grupocsv.com/signal/</a></td><td>GitHub Pages (VitePress)</td></tr>
<tr><td><strong>CMM</strong></td><td>Catálogo versionado de materiais e medicamentos</td><td><a href="https://cmm.grupocsv.com">cmm.grupocsv.com</a></td><td>Cloudflare Worker + Assets</td></tr>
<tr><td><strong>Themis™</strong></td><td>Suporte técnico médico jurídico.</td><td><a href="https://themis.grupocsv.com">themis.grupocsv.com</a></td><td>Cloudflare Worker + Workflows + R2 + Supabase</td></tr>
<tr><td><strong>Deck™</strong></td><td>Painel de contexto ativo</td><td><a href="https://deck.grupocsv.com">deck.grupocsv.com</a></td><td>Cloudflare Pages</td></tr>
<tr><td><strong>Relay™</strong></td><td>Mensagens institucionais padronizadas</td><td><a href="https://relay.axcare.com.br">relay.axcare.com.br</a></td><td>Manus (React + TS + Tailwind)</td></tr>
<tr><td><strong>RTAV™</strong></td><td>Referencial Técnico de Avaliação por Valor</td><td><a href="https://rtav.axcare.app">rtav.axcare.app</a></td><td>Manus (React + TS + Tailwind)</td></tr>
<tr><td><strong>Panta™</strong></td><td>Omnisearch federado (busca unificada)</td><td><a href="https://panta.grupocsv.com">panta.grupocsv.com</a></td><td>VPS-CSV (FastAPI + Cloudflare Tunnel)</td></tr>
<tr><td><strong>Panta v2 documental</strong></td><td>Pesquisa textual autorizada da Central; API/MCP validados, busca habilitada nesta versão do Hub</td><td><a href="/_infra/ferramentas/panta-v2">Guia da pesquisa documental</a></td><td>VPS-CSV, Docker isolado e SQLite privado; acesso interno pelo csv-documents</td></tr>
<tr><td><strong>Central de Documentos</strong></td><td>Catálogo documental privado e multi-tenant</td><td><a href="https://hub.grupocsv.com/documentos/?portal=grupo-csv">hub.grupocsv.com/documentos/</a></td><td>GitHub Pages + Cloudflare Worker, D1, R2 privado e Queue</td></tr>
<tr><td><strong>NFS-e AxiaCare</strong></td><td>Emissão controlada de NFS-e com prévia oficial, aprovação pelo valor líquido, DANFSe NT 008/2026 e integração de agentes</td><td><a href="https://hub.grupocsv.com/axia/nota-fiscal.html">hub.grupocsv.com/axia/nota-fiscal.html</a></td><td>GitHub Pages + Worker nfse-api + D1 csv-hub + R2 privado + emissor privado na VPS-CSV</td></tr>
<tr><td><strong>NFS-e Grupo CSV</strong></td><td>Área multiempresa com navegação para celular e desktop; emissão v2 desabilitada e legado preservado</td><td><a href="https://hub.grupocsv.com/grupo-csv/nfse/">hub.grupocsv.com/grupo-csv/nfse/</a><br><a href="https://nfse-mcp.grupocsv.com/mcp">nfse-mcp.grupocsv.com/mcp</a></td><td>GitHub Pages, API privada, MCP e emissor privado</td></tr>
<tr><td><strong>Discovery™</strong></td><td>Diagnóstico estratégico para OPSS</td><td><a href="https://discovery.axcare.app">discovery.axcare.app</a></td><td>Manus (React + TS + Tailwind)</td></tr>
</tbody>
</table>
<div class="resource-grid tri">
<a class="resource-btn" href="/_infra/ferramentas/compass">Compass™</a>
<a class="resource-btn" href="/_infra/ferramentas/signal">Signal™</a>
<a class="resource-btn" href="/_infra/ferramentas/cmm">CMM</a>
<a class="resource-btn" href="/_infra/ferramentas/themis">Themis™</a>
<a class="resource-btn" href="/_infra/ferramentas/deck">Deck™</a>
<a class="resource-btn axia" href="/_infra/ferramentas/relay">Relay™</a>
<a class="resource-btn axia" href="/_infra/ferramentas/rtav">RTAV™</a>
<a class="resource-btn" href="/_infra/ferramentas/panta">Panta™</a>
<a class="resource-btn" href="/_infra/ferramentas/panta-v2">Panta v2 documental</a>
<a class="resource-btn dark-btn" href="/_infra/central-documentos">Central de Documentos</a>
<a class="resource-btn axia" href="/_infra/manuais/nfse-axiacare">NFS-e AxiaCare</a>
<a class="resource-btn" href="/_infra/manuais/nfse-grupo-csv">NFS-e Grupo CSV — Estado de Ativação</a>
<a class="resource-btn axia" href="/_infra/ferramentas/discovery">Discovery™</a>
</div>
<p class="section-desc">Manuais operacionais: <a href="/_infra/manuais/central-documentos">Central de Documentos</a>, <a href="/_infra/manuais/panta-v2">Panta v2</a>, <a href="/_infra/manuais/mcp-extensio">MCP Extensio</a>, <a href="/_infra/manuais/nfse-axiacare">NFS-e AxiaCare</a> e <a href="/_infra/manuais/nfse-grupo-csv">NFS-e Grupo CSV</a>. O estado de ativação, os limites e as fontes técnicas constam nas páginas correspondentes.</p>
</div>

<!-- 2. BACKEND SERVERLESS -->
<div class="frame">
<h2 class="section-title">2. Backend Serverless (Cloudflare Workers)</h2>
<p class="section-desc">Workers registrados nesta documentação, com rotas, bindings e função.</p>

<h3 class="subsection-title">Workers do Hub CSV</h3>
<table class="infra-table">
<thead><tr><th>Worker</th><th>Rota / Domínio</th><th>Bindings</th><th>Função</th></tr></thead>
<tbody>
<tr><td><code>csv-gateway</code></td><td>api.grupocsv.com/*</td><td>D1: csv-hub, Secrets</td><td>API gateway central</td></tr>
<tr><td><code>csv-auth</code></td><td>csv-auth.guilherme-thom.workers.dev</td><td>D1: csv-hub, KV: csv-config, Secret</td><td>Autenticação e sessões (v4.1.0)</td></tr>
<tr><td><code>csv-ai</code></td><td>csv-ai.guilherme-thom.workers.dev</td><td>D1: csv-hub, Secret</td><td>Assistente IA contextual</td></tr>
<tr><td><code>csv-data</code></td><td>csv-data.guilherme-thom.workers.dev</td><td>D1: csv-hub, KV: csv-config</td><td>Dados e configurações</td></tr>
<tr><td><code>csv-cron</code></td><td>csv-cron.guilherme-thom.workers.dev</td><td>D1: csv-hub, KV: csv-config, Secret</td><td>Tarefas agendadas (v2.1)</td></tr>
<tr><td><code>csv-email</code></td><td>csv-email.guilherme-thom.workers.dev</td><td>Secret: RESEND_API_KEY</td><td>E-mail + submissions</td></tr>
<tr><td><code>csv-mail</code></td><td>mail-api.grupocsv.com/*</td><td>D1: csv-hub, Secrets</td><td>E-mail agêntico (templates)</td></tr>
<tr><td><code>csv-webhook</code></td><td>csv-webhook.guilherme-thom.workers.dev</td><td>Secret</td><td>Webhooks</td></tr>
<tr><td><code>csv-propostas</code></td><td>csv-propostas.guilherme-thom.workers.dev</td><td>R2: csv-propostas, Secret</td><td>Propostas comerciais</td></tr>
<tr><td><code>csv-assets</code></td><td>assets.grupocsv.com/*</td><td>R2: csv-open-pages</td><td>Serviço de assets estáticos</td></tr>
<tr><td><code>csv-open-pages</code></td><td>open.grupocsv.com/*</td><td>KV: csv-open-pages, R2: csv-open-pages</td><td>Páginas públicas com toggle e auth gate</td></tr>
<tr><td><code>csv-open-auth</code></td><td>csv-open-auth.guilherme-thom.workers.dev</td><td>KV: csv-open-auth</td><td>Autenticação para Open Pages (Auth Gate)</td></tr>
<tr><td><code>hub-unimedgv</code></td><td>hub.unimedgv.com/*</td><td>KV: hub-unimedgv-kv, R2: hub-unimedgv</td><td>Páginas públicas exclusivas Unimed GV</td></tr>
<tr><td><code>csv-links</code></td><td>csv.online/*, www.csv.online/*, links-api.grupocsv.com</td><td>D1: csv-links, KV: rotas publicadas, Service Binding: csv-auth; Cron diário 09:00 UTC e Cron a cada 5 minutos (link <code>blog</code> no post mais recente)</td><td>Central de Links: links curtos rotativos e estáticos e API administrativa do Admin</td></tr>
<tr><td><code>csv-documents</code></td><td>documentos-api.grupocsv.com</td><td>Service Binding: csv-auth, D1: csv-documents, R2: csv-documents-private, Queue; integração Panta v2 validada por API/MCP</td><td>Control plane privado e multi-tenant da Central de Documentos</td></tr>
<tr><td><code>csv-documents-monitor</code></td><td>Cron Trigger; sem rota pública</td><td>D1: csv-documents, APIs de observabilidade e notificação</td><td>Monitor independente do Worker, Queue, DLQ, processador e ClamAV</td></tr>
</tbody>
</table>

<h3 class="subsection-title">Workers de Produtos</h3>
<table class="infra-table">
<thead><tr><th>Worker</th><th>Rota / Domínio</th><th>Bindings</th><th>Função</th></tr></thead>
<tbody>
<tr><td><code>deck-vision</code></td><td>deck-vision.guilherme-thom.workers.dev</td><td>Secret: OPENAI_API_KEY</td><td>Análise visual Deck (GPT-4o)</td></tr>
<tr><td><code>decks-worker</code></td><td>decks.grupocsv.com/*</td><td>R2: decks</td><td>Geração e armazenamento de PPTX</td></tr>
<tr><td><code>tnumm</code></td><td>cmm.grupocsv.com/*</td><td>D1: tnumm-control, R2: tnumm-evidence</td><td>WebApp, API e atualização governada do CMM</td></tr>
<tr><td><code>themis</code></td><td>themis.grupocsv.com/*</td><td>Workflow: <code>themis-processing</code>, R2: <code>themis-private</code>, Supabase, Workers AI e AI Gateway <code>themis-generation</code></td><td>WebApp interno para análise documental e processamento durável; piloto limitado a dados sintéticos, com casos classificados como <code>restricted</code> bloqueados</td></tr>
<tr><td><code>tea-dataset-api</code></td><td>tea-dataset-api.guilherme-thom.workers.dev</td><td>D1: csv-hub, Secrets</td><td>Backend TEA (Data Set)</td></tr>
<tr><td><code>thera-contact</code></td><td>api.thera.tech/*</td><td>Secrets</td><td>Formulário de contato Thera</td></tr>
<tr><td><code>slides-worker</code></td><td>slides-worker.guilherme-thom.workers.dev</td><td>Secrets</td><td>Geração de slides (Slides CSV)</td></tr>
</tbody>
</table>

<h3 class="subsection-title">Workers de Agentes e Automações</h3>
<table class="infra-table">
<thead><tr><th>Worker</th><th>Rota / Domínio</th><th>Bindings</th><th>Função</th></tr></thead>
<tbody>
<tr><td><code>whatsapp-webhook</code></td><td>webhook.grupocsv.com/*</td><td>D1: whatsapp-brain</td><td>Webhook WhatsApp (WABA)</td></tr>
<tr><td><code>extensio-mcp</code></td><td>extensio-mcp.guilherme-thom.workers.dev</td><td>D1: csv-hub, D1: whatsapp-brain, Service Binding: csv-documents, Secrets</td><td>MCP Server Extensio, incluindo operação tenant-aware da Central de Documentos</td></tr>
<tr><td><code>extensio-daily-pipeline</code></td><td>extensio-daily-pipeline.guilherme-thom.workers.dev</td><td>Secrets</td><td>Pipeline diário Extensio</td></tr>
<tr><td><code>agent-context-bridge</code></td><td>agent-context-bridge.guilherme-thom.workers.dev</td><td>Secrets: SUPABASE_URL, SUPABASE_KEY</td><td>MCP de contexto entre agentes (ACB)</td></tr>
<tr><td><code>manus-webhook</code></td><td>manus-webhook.guilherme-thom.workers.dev</td><td>Secrets</td><td>Receptor de webhooks do Manus</td></tr>
<tr><td><code>resend-webhook</code></td><td>resend-webhook.guilherme-thom.workers.dev</td><td>Secrets</td><td>Webhook Resend para Supabase</td></tr>
<tr><td><code>extensio-mcp-anthropic</code></td><td>extensio-mcp-anthropic.guilherme-thom.workers.dev</td><td>KV: extensio-mcp-anthropic-oauth, Secrets</td><td>MCP Server Extensio (protocolo Anthropic)</td></tr>
<tr><td><code>navia-email-ingest</code></td><td>navia-email-ingest.guilherme-thom.workers.dev</td><td>Secrets</td><td>Ingestão de e-mails do Navia</td></tr>
<tr><td><code>deck-mcp</code></td><td>deck-mcp.guilherme-thom.workers.dev</td><td>D1, Secrets</td><td>MCP Server do Deck</td></tr>
<tr><td><code>whisper-proxy</code></td><td>whisper-proxy.guilherme-thom.workers.dev</td><td>Secrets</td><td>Proxy para transcrição de áudio (Whisper)</td></tr>
<tr><td><code>axiacare-methods-mcp</code></td><td>axiacare-methods-mcp.guilherme-thom.workers.dev</td><td>D1: axiacare-methods, R2: axiacare-methods, Secrets</td><td>Methods Registry AxiaCare (API de metodos canonicos)</td></tr>
</tbody>
</table>

<h3 class="subsection-title">Workers Externos (Criale, CRT, Digital Deck)</h3>
<table class="infra-table">
<thead><tr><th>Worker</th><th>Rota / Domínio</th><th>Função</th></tr></thead>
<tbody>
<tr><td><code>criale-ai</code></td><td>criale-ai.guilherme-thom.workers.dev</td><td>IA para Criale</td></tr>
<tr><td><code>criale-todo</code></td><td>criale-todo.guilherme-thom.workers.dev</td><td>Tarefas Criale</td></tr>
<tr><td><code>criale-core</code></td><td>criale-core.guilherme-thom.workers.dev</td><td>MCP Server do Criale Core</td></tr>
<tr><td><code>crt</code></td><td>crt.guilherme-thom.workers.dev</td><td>CRT</td></tr>
<tr><td><code>digital-deck-api</code></td><td>digital-deck-api.guilherme-thom.workers.dev</td><td>API de leads, gates e campanhas</td></tr>
</tbody>
</table>
<h3 class="subsection-title">Workers de Saúde e Dados</h3>
<table class="infra-table">
<thead><tr><th>Worker</th><th>Rota / Domínio</th><th>Bindings</th><th>Função</th></tr></thead>
<tbody>
<tr><td><code>unimed-cooperados-page</code></td><td>unimed-cooperados-page.guilherme-thom.workers.dev</td><td>D1, KV: cooperados-api-keys</td><td>Página de cooperados Unimed GV</td></tr>
<tr><td><code>rd-icds</code></td><td>rd-icds.guilherme-thom.workers.dev</td><td>Secrets</td><td>Relatório de Desempenho ICDS</td></tr>
<tr><td><code>drg-data-proxy</code></td><td>drg-data-proxy.guilherme-thom.workers.dev</td><td>Secrets</td><td>Proxy de dados DRG Brasil</td></tr>
<tr><td><code>drg-ai-proxy</code></td><td>drg-ai-proxy.guilherme-thom.workers.dev</td><td>Secrets</td><td>Proxy de IA para DRG</td></tr>
<tr><td><code>spectra-api</code></td><td>spectra-api.guilherme-thom.workers.dev</td><td>D1: spectra-db, KV: spectra-sessions, KV: spectra-config, R2: spectra-assets, R2: spectra-knowledge</td><td>API Principal Spectra</td></tr>
<tr><td><code>nfse-api</code></td><td>api.grupocsv.com/nfse/*</td><td>Service Binding: csv-auth; D1: csv-hub; R2: nfse-pdfs</td><td>API NFS-e 4.0.0: legado AxiaCare preservado e plataforma multiempresa publicada, com emissão v2 desabilitada; cancelamento desabilitado e substituição indisponível</td></tr>
</tbody>
</table>

<div style="margin-top: 12px;">
<a class="resource-btn dark-btn" href="/_infra/technical-architecture" style="display:inline-flex; max-width: 400px;">Arquitetura Técnica Completa</a>
</div>
</div>

<!-- 3. BANCOS DE DADOS -->
<div class="frame">
<h2 class="section-title">3. Bancos de Dados (D1 e Supabase)</h2>
<p class="section-desc">Bancos gerenciados usados pelos serviços e produtos do ecossistema.</p>
<h3 class="subsection-title">Cloudflare D1</h3>
<table class="infra-table">
<thead><tr><th>Banco</th><th>ID</th><th>Tamanho</th><th>Tabelas</th><th>Uso</th></tr></thead>
<tbody>
<tr><td><code>csv-hub</code></td><td><code>6fac03eb-4c71-40d5-8edf-7fb0f2e27d37</code></td><td>≈ 0,9 MB</td><td>48</td><td>Hub principal, incluindo autenticação, logs e control plane da NFS-e v3</td></tr>
<tr><td><code>whatsapp-brain</code></td><td><code>db907899-3b4d-43b3-b2d4-f429bad2a88a</code></td><td>98 MB</td><td>4</td><td>Cérebro do WhatsApp (Extensio)</td></tr>
<tr><td><code>ccrt</code></td><td><code>8adfc2da-379f-4983-a19c-4d089b5e0fdc</code></td><td>52 KB</td><td>-</td><td>CRT</td></tr>
<tr><td><code>tnumm-control</code></td><td><code>a42b50a8-0665-43f6-a243-f77c01e7fe2c</code></td><td>—</td><td>—</td><td>Controle operacional, sessões e auditoria do CMM</td></tr>
<tr><td><code>csv-documents</code></td><td><code>2e36c57f-1ab0-457b-ae1e-442168435b34</code></td><td>—</td><td>—</td><td>Fonte de verdade da Central: tenants, papéis, ACL, documentos, versões, jobs e auditoria</td></tr>
</tbody>
</table>

<h3 class="subsection-title">Supabase Postgres</h3>
<table class="infra-table">
<thead><tr><th>Projeto</th><th>Referência</th><th>Região</th><th>Uso</th></tr></thead>
<tbody>
<tr><td><code>themis</code></td><td><code>hstoxemjhpdltzwrmbkf</code></td><td><code>sa-east-1</code></td><td>Autenticação, perfis, RLS, casos, evidências e auditoria da Themis™</td></tr>
</tbody>
</table>

<h3 class="subsection-title">Tabelas Fiscais do csv-hub</h3>
<table class="infra-table">
<thead><tr><th>Tabela</th><th>Descrição</th></tr></thead>
<tbody>
<tr><td><code>auth_sessions</code></td><td>Sessões ativas (token, tenant_id, user_email, expires_at)</td></tr>
<tr><td><code>access_logs</code></td><td>Logs de acesso (tenant_id, user_email, action, ip, device, country)</td></tr>
<tr><td><code>access_requests</code></td><td>Solicitações pendentes (name, email, tenant_id, status)</td></tr>
<tr><td><code>users</code></td><td>Usuários (email, name, password_hash, status)</td></tr>
<tr><td><code>user_tenants</code></td><td>Relação usuário-tenant (multi-tenant)</td></tr>
<tr><td><code>config</code></td><td>Configurações do sistema</td></tr>
<tr><td><code>nf_tomadores</code></td><td>Tomadores de serviço para NF</td></tr>
<tr><td><code>nf_servicos</code></td><td>Serviços prestados para NF</td></tr>
<tr><td><code>nf_solicitacoes</code></td><td>Solicitações de NF emitidas</td></tr>
<tr><td><code>nf_dados_bancarios</code></td><td>Dados bancários</td></tr>
<tr><td><code>nfse_profiles</code> e <code>nfse_profile_versions</code></td><td>Perfis fiscais versionados e suas regras de cálculo</td></tr>
<tr><td><code>nfse_roles</code></td><td>Papéis fiscais por identidade individual</td></tr>
<tr><td><code>nfse_requests</code>, <code>nfse_request_snapshots</code> e <code>nfse_approvals</code></td><td>Solicitações, snapshots imutáveis e aprovações com valor líquido confirmado</td></tr>
<tr><td><code>nfse_operations</code> e <code>nfse_idempotency</code></td><td>Operações e prevenção de duplicidade</td></tr>
<tr><td><code>nfse_documents</code> e <code>nfse_events</code></td><td>Documentos privados e eventos oficiais</td></tr>
<tr><td><code>nfse_audit</code></td><td>Auditoria das ações fiscais e dos downloads de PDF</td></tr>
<tr><td><code>tea_submissions</code></td><td>Submissões dataset TEA</td></tr>
<tr><td><code>tea_answers</code></td><td>Respostas dataset TEA</td></tr>
<tr><td><code>tea_users</code></td><td>Usuários TEA</td></tr>
<tr><td><code>tea_organizations</code></td><td>Organizações TEA</td></tr>
<tr><td><code>tea_audit_logs</code></td><td>Auditoria TEA</td></tr>
<tr><td><code>proposals</code></td><td>Propostas comerciais</td></tr>
<tr><td><code>email_logs</code></td><td>Logs de e-mails</td></tr>
<tr><td><code>api_logs</code></td><td>Logs de API</td></tr>
<tr><td><code>form_submissions</code></td><td>Submissões de formulários</td></tr>
<tr><td><code>webhook_events</code></td><td>Eventos webhook</td></tr>
<tr><td><code>_cf_KV</code></td><td>Tabela interna Cloudflare</td></tr>
</tbody>
</table>
</div>

<!-- 4. KV E R2 -->
<div class="frame">
<h2 class="section-title">4. Key-Value Store (KV) e Object Storage (R2)</h2>

<h3 class="subsection-title">KV Namespaces</h3>
<table class="infra-table">
<thead><tr><th>Namespace</th><th>ID</th><th>Uso</th></tr></thead>
<tbody>
<tr><td><code>csv-config</code></td><td><code>dc02d334d6e04075a7adf7e801e86d7e</code></td><td>Senhas de portais, webhooks, configurações</td></tr>
<tr><td><code>csv-open-pages</code></td><td><code>7a21d052398e4724aabb3d3c62372d12</code></td><td>Metadados de páginas públicas (Open Pages)</td></tr>
</tbody>
</table>

<h3 class="subsection-title">R2 Buckets</h3>
<table class="infra-table">
<thead><tr><th>Bucket</th><th>Domínio Público</th><th>Uso</th></tr></thead>
<tbody>
<tr><td><code>csv-open-pages</code></td><td>assets.grupocsv.com, open.grupocsv.com</td><td>Open Pages + Assets visuais</td></tr>
<tr><td><code>hub-unimedgv</code></td><td>hub.unimedgv.com</td><td>Open Pages exclusivas Unimed GV</td></tr>
<tr><td><code>csv-propostas</code></td><td>propostas.axcare.com.br</td><td>Propostas comerciais (PDF)</td></tr>
<tr><td><code>decks</code></td><td>decks.grupocsv.com</td><td>Apresentações PPTX geradas</td></tr>
<tr><td><code>slides</code></td><td>-</td><td>Slides gerados via Markdown</td></tr>
<tr><td><code>hub-csv-knowledge</code></td><td>-</td><td>Base vetorial para AI Search (191 objetos)</td></tr>
<tr><td><code>spectra-assets</code></td><td>-</td><td>Assets visuais do Spectra AI</td></tr>
<tr><td><code>spectra-knowledge</code></td><td>-</td><td>Base de conhecimento do Spectra AI</td></tr>
<tr><td><code>vps-csv-backups</code></td><td>-</td><td>Backups criptografados da VPS-CSV (Restic)</td></tr>
<tr><td><code>gabi-assets</code></td><td>-</td><td>Assets de projetos associados</td></tr>
<tr><td><code>rd-icds-uploads</code></td><td>-</td><td>Uploads do Relatório de Desempenho ICDS</td></tr>
<tr><td><code>axiacare-methods</code></td><td>-</td><td>Arquivos do Methods Registry AxiaCare</td></tr>
<tr><td><code>tnumm-evidence</code></td><td>Privado</td><td>Arquivos oficiais, manifestos e evidências de processamento do CMM</td></tr>
<tr><td><code>themis-private</code></td><td>Privado</td><td>Documentos originais, intermediários e exportações da Themis™</td></tr>
<tr><td><code>csv-documents-private</code></td><td>Privado</td><td>Originais e derivados da Central; acesso somente pelo control plane autorizado</td></tr>
<tr><td><code>nfse-pdfs</code></td><td>Privado</td><td>PDFs fiscais da NFS-e AxiaCare; entrega exclusiva pela API autenticada</td></tr>
</tbody>
</table>

<h3 class="subsection-title">Queues da Central de Documentos</h3>
<table class="infra-table">
<thead><tr><th>Recurso</th><th>Função</th></tr></thead>
<tbody>
<tr><td><code>csv-documents-jobs</code></td><td>Transporte assíncrono de jobs com IDs opacos</td></tr>
<tr><td><code>csv-documents-jobs-dlq</code></td><td>Dead-letter queue para falhas esgotadas e recuperação auditada</td></tr>
</tbody>
</table>
<p class="section-desc">A sincronização Panta v2 reutiliza jobs, outbox e Queue existentes, sem criar outro acervo. O cron do Worker reconcilia revisões do D1 a cada cinco minutos, além da fila e do processamento. Os testes produtivos pela Central/Extensio passaram nos cinco tenants, com isolamento, políticas, troca de versão, exclusão e reconstrução de documento. Esta versão do Hub habilita a busca após essa validação; a sessão humana permanece não aferida. Ao encerrar a validação em 16/09/2026, os cinco canários estavam excluídos logicamente, com consulta 404 e busca sem resultados. Consulte <a href="/_infra/ferramentas/panta-v2#disponibilidade">versões, evidências e limites da verificação</a>.</p>
</div>

<!-- 5. DOMINIOS E DNS -->
<div class="frame">
<h2 class="section-title">5. Domínios e DNS</h2>
<p class="section-desc">Todas as zonas DNS gerenciadas na Cloudflare com SSL Full Strict.</p>

<h3 class="subsection-title">Zonas Cloudflare</h3>
<table class="infra-table">
<thead><tr><th>Domínio</th><th>Zone ID</th></tr></thead>
<tbody>
<tr><td>grupocsv.com</td><td><code>8a8f9adb4965260df64447c732f9ebbd</code></td></tr>
<tr><td>guithome.com.br</td><td><code>63a6c58d3f7aec9fa79be5fc0bb4b7be</code></td></tr>
<tr><td>axcare.com.br</td><td><code>2a2af254f84a3dbf588e4c7f3a0a3c8e</code></td></tr>
<tr><td>axcare.app</td><td><code>57f5f50766ac9713f8682d16d53331fb</code></td></tr>
<tr><td>axcare.ai</td><td><code>246edfbaeffc09b741a1bb2e830d52a9</code></td></tr>
<tr><td>thera.tech</td><td><code>3fdeeb868c665ec33947eb6b51be75b8</code></td></tr>
<tr><td>thera.med.br</td><td><code>c0c702aabca32d3c57e1718eade9f2f0</code></td></tr>
<tr><td>theramed.ai</td><td><code>013c68695048d30445273ade3e5f4ac4</code></td></tr>
<tr><td>medvalor.med.br</td><td><code>25823a280daf10098aadfc42904e4f85</code></td></tr>
</tbody>
</table>

<h3 class="subsection-title">Subdomínios Principais</h3>
<table class="infra-table">
<thead><tr><th>Subdomínio</th><th>Destino</th><th>Função</th></tr></thead>
<tbody>
<tr><td>hub.grupocsv.com</td><td>grupocsv.github.io</td><td>Hub principal (GitHub Pages)</td></tr>
<tr><td>api.grupocsv.com</td><td>Worker csv-gateway</td><td>API gateway</td></tr>
<tr><td>api.grupocsv.com/nfse/*</td><td>Worker nfse-api</td><td>API privada de NFS-e, com legado AxiaCare preservado e v2 desabilitada; somente o health check geral é público</td></tr>
<tr><td>mail-api.grupocsv.com</td><td>Worker csv-mail</td><td>E-mail agêntico</td></tr>
<tr><td>webhook.grupocsv.com</td><td>Worker whatsapp-webhook</td><td>Webhook WhatsApp</td></tr>
<tr><td>open.grupocsv.com</td><td>Worker csv-open-pages</td><td>Páginas públicas</td></tr>
<tr><td>csv.online, www.csv.online</td><td>Worker csv-links</td><td>Links curtos (Central de Links)</td></tr>
<tr><td>links-api.grupocsv.com</td><td>Worker csv-links</td><td>API administrativa da Central de Links</td></tr>
<tr><td>assets.grupocsv.com</td><td>Worker csv-assets</td><td>Assets estáticos</td></tr>
<tr><td>documentos-api.grupocsv.com</td><td>Worker csv-documents</td><td>API privada da Central de Documentos</td></tr>
<tr><td>documentos-processor.grupocsv.com</td><td>Processador isolado</td><td>Validação, antivírus, extração e derivados documentais</td></tr>
<tr><td>cmm.grupocsv.com</td><td>Worker tnumm</td><td>CMM — Catálogo de Materiais e Medicamentos</td></tr>
<tr><td>tnumm.grupocsv.com</td><td>Worker tnumm</td><td>Compatibilidade técnica do CMM</td></tr>
<tr><td>themis.grupocsv.com</td><td>Worker themis</td><td>Themis™ — Suporte técnico médico jurídico.</td></tr>
<tr><td>deck.grupocsv.com</td><td>Cloudflare Pages</td><td>Deck™</td></tr>
<tr><td>decks.grupocsv.com</td><td>Worker decks-worker</td><td>Geração de PPTX</td></tr>
<tr><td>pay.grupocsv.com</td><td>Stripe</td><td>Checkout Criale</td></tr>
<tr><td>propostas.axcare.com.br</td><td>R2 public</td><td>Propostas PDF</td></tr>
<tr><td>relay.axcare.com.br</td><td>cname.manus.space</td><td>Relay™</td></tr>
<tr><td>rtav.axcare.app</td><td>cname.manus.space</td><td>RTAV™</td></tr>
<tr><td>api.thera.tech</td><td>Worker thera-contact</td><td>API Thera</td></tr>
<tr><td>thera.tech</td><td>cname.manus.space</td><td>Site Thera</td></tr>
<tr><td>spectra.thera.tech</td><td>cname.manus.space</td><td>Spectra AI</td></tr>
<tr><td>discovery.axcare.app</td><td>cname.manus.space</td><td>Discovery™</td></tr>
<tr><td>hooks.grupocsv.com</td><td>Cloudflare Tunnel (VPS-CSV)</td><td>Webhook Receiver v2</td></tr>
<tr><td>panta.grupocsv.com</td><td>Cloudflare Tunnel (VPS-CSV)</td><td>Panta™</td></tr>
<tr><td>panta-v2.grupocsv.com</td><td>Cloudflare Tunnel → VPS-CSV 127.0.0.1:8092</td><td>Serviço documental v2 publicado; API interna protegida, integração por Central/Extensio validada</td></tr>
<tr><td>claw.grupocsv.com</td><td>Cloudflare Tunnel (VPS Hostinger)</td><td>OpenClaw bilateral</td></tr>
<tr><td>n8n.grupocsv.com</td><td>Cloudflare Tunnel (VPS-CSV)</td><td>n8n (automação de workflows)</td></tr>
<tr><td>unimedgv.com</td><td>Cloudflare</td><td>Domínio Unimed GV</td></tr>
</tbody>
</table>
</div>

<!-- 6. AGENTES DE IA -->
<div class="frame">
<h2 class="section-title">6. Agentes de IA</h2>
<p class="section-desc">Três agentes coordenados operam o ecossistema digital do Grupo CSV.</p>
<table class="infra-table">
<thead><tr><th>Agente</th><th>Função</th><th>Infraestrutura</th><th>Comunicação</th></tr></thead>
<tbody>
<tr><td><strong>Manus</strong></td><td>Agente principal: tarefas complexas, desenvolvimento, deploy, pesquisa</td><td>Sandbox isolado (Manus Cloud)</td><td>API Manus, Webhook, MCP</td></tr>
<tr><td><strong>OpenClaw</strong></td><td>Agente autônomo 24/7: WhatsApp (Extensio), heartbeat, cron jobs</td><td>VPS Hostinger (extensio-vps)</td><td>WhatsApp (WABA), API Manus</td></tr>
<tr><td><strong>Claude</strong></td><td>Agente de desenvolvimento: coding sessions locais</td><td>Claude Code (local)</td><td>Terminal, GitHub</td></tr>
<tr><td><strong>Hermes</strong></td><td>Agente auxiliar: execução de tarefas delegadas</td><td>VPS Hostinger (Docker, Claude Haiku 4.5)</td><td>MCPs (Extensio, ACB, Deck) e ferramentas nativas</td></tr>
</tbody>
</table>

<h3 class="subsection-title">Ponte de Contexto (ACB)</h3>
<p class="section-desc">A comunicação entre agentes é feita via Agent Context Bridge (ACB) no Supabase do OpenClaw. O Worker <code>agent-context-bridge</code> expõe ferramentas MCP: <code>log_activity</code>, <code>log_file</code>, <code>log_decision</code>, <code>get_recent_activities</code>, <code>get_project_context</code>, <code>search_activities</code>.</p>

<h3 class="subsection-title">Extensio (MCP Server)</h3>
<p class="section-desc">O Worker <code>extensio-mcp</code> é o servidor MCP do Extensio, com acesso a D1 (csv-hub, whatsapp-brain), AI Search, Notion, OpenAI, Gemini e à Central de Documentos por Service Binding. As ferramentas documentais exigem tenant explícito e credencial de serviço revogável; a API revalida os escopos. O <code>extensio-daily-pipeline</code> executa o pipeline diário com envio de e-mail via csv-mail. Manual técnico para agentes: <a href="/_infra/manuais/mcp-extensio">MCP Extensio</a> (edição de 01/11/2026).</p>
</div>

<!-- 7. AI SEARCH -->
<div class="frame">
<h2 class="section-title">7. AI Search (Busca Semântica)</h2>
<p class="section-desc">Cloudflare AutoRAG indexa automaticamente todo o conteúdo do Hub para busca semântica via API REST.</p>
<table class="infra-table">
<thead><tr><th>Campo</th><th>Valor</th></tr></thead>
<tbody>
<tr><td>Instância</td><td><code>hub-csv</code></td></tr>
<tr><td>Bucket R2</td><td><code>hub-csv-knowledge</code> (191 objetos, 384 vetores)</td></tr>
<tr><td>Embedding</td><td>qwen3-embedding-0.6b (2048 tokens/chunk, 10% overlap)</td></tr>
<tr><td>AI Gateway</td><td><code>csv_ai_gateway</code></td></tr>
<tr><td>Sincronização</td><td>Automática: push na main → GitHub Actions → R2 → re-index</td></tr>
</tbody>
</table>
<div style="margin-top: 12px;">
<a class="resource-btn secondary" href="/_infra/ai-search">Documentação Completa do AI Search</a>
</div>
</div>

<!-- 8. APIS EXTERNAS -->
<div class="frame">
<h2 class="section-title">8. APIs e Serviços Externos</h2>
<table class="infra-table">
<thead><tr><th>Serviço</th><th>Uso</th><th>Detalhes</th></tr></thead>
<tbody>
<tr><td><strong>Resend</strong></td><td>E-mail transacional</td><td>Domínios: mail.grupocsv.com, thera.tech, veritas.thera.tech, spectra.thera.tech</td></tr>
<tr><td><strong>OpenAI</strong></td><td>GPT-4o (deck-vision, varredura ortográfica, csv-ai)</td><td>Via Cloudflare AI Gateway</td></tr>
<tr><td><strong>Google Gemini</strong></td><td>Extensio MCP, Daily Pipeline</td><td>API direta</td></tr>
<tr><td><strong>Stripe</strong></td><td>Pagamentos Criale</td><td>Checkout: pay.grupocsv.com, Webhook: Supabase</td></tr>
<tr><td><strong>Supabase</strong></td><td>Backend Criale + Repositório clínico AxiaCare</td><td>Projetos: criale, axiacare</td></tr>
<tr><td><strong>GitHub API</strong></td><td>Changelog (csv-cron), deploy, sync R2</td><td>GitHub Actions + API REST</td></tr>
<tr><td><strong>Notion API</strong></td><td>Extensio, Daily Pipeline, Dicionário Oficial</td><td>Via NOTION_TOKEN</td></tr>
<tr><td><strong>Manus API</strong></td><td>Criação de tarefas, polling, webhooks</td><td>OpenClaw → Manus via extensio__manus_create_task</td></tr>
<tr><td><strong>Anthropic (Claude)</strong></td><td>Hermes Agent, Claude Code, extensio-mcp-anthropic</td><td>API direta + MCP</td></tr>
<tr><td><strong>Vectorize.io (Hindsight)</strong></td><td>Memória persistente de longo prazo</td><td>Memory Bank: hindsight_extensio</td></tr>
<tr><td><strong>Healthchecks.io</strong></td><td>Monitoramento de cron jobs VPS-CSV</td><td>9 checks ativos</td></tr>
<tr><td><strong>ElevenLabs</strong></td><td>TTS e geração de áudio</td><td>API direta</td></tr>
<tr><td><strong>OpenRouter</strong></td><td>Roteamento de modelos (OpenClaw)</td><td>API direta</td></tr>
<tr><td><strong>Cloudflare AI</strong></td><td>AutoRAG, AI Gateway, embeddings</td><td>Workers AI + AI Gateway csv_ai_gateway</td></tr>
<tr><td><strong>Cloudflare AI — Themis™</strong></td><td>Piloto Workers AI</td><td>AI Gateway <code>themis-generation</code>; somente dados sintéticos, com casos classificados como <code>restricted</code> bloqueados</td></tr>
</tbody>
</table>
</div>

<!-- 9. COMUNICAÇÃO -->
<div class="frame">
<h2 class="section-title">9. Comunicação</h2>

<h3 class="subsection-title">WhatsApp Business API (WABA)</h3>
<p class="section-desc">O Extensio (OpenClaw) gerencia o WhatsApp do Grupo CSV via WABA. O webhook <code>webhook.grupocsv.com</code> recebe mensagens e armazena no D1 <code>whatsapp-brain</code>. Templates Meta são gerenciados via Zapier MCP.</p>

<h3 class="subsection-title">E-mail</h3>
<table class="infra-table">
<thead><tr><th>Worker</th><th>Endpoint</th><th>Uso</th></tr></thead>
<tbody>
<tr><td><code>csv-email</code></td><td>csv-email.guilherme-thom.workers.dev</td><td>E-mail genérico + submissions</td></tr>
<tr><td><code>csv-mail</code></td><td>mail-api.grupocsv.com</td><td>E-mail agêntico com templates (Signal, relatórios, notificações)</td></tr>
</tbody>
</table>
<p class="section-desc">Domínio de envio: <code>mail.grupocsv.com</code> (Resend). Autenticação csv-mail: Bearer token via header Authorization.</p>
</div>

<!-- 10. AUTENTICAÇÃO -->
<div class="frame">
<h2 class="section-title">10. Autenticação</h2>
<p class="section-desc">Sistema multi-tenant com dois fluxos distintos.</p>
<table class="infra-table">
<thead><tr><th>Tipo</th><th>Portais</th><th>Método</th></tr></thead>
<tbody>
<tr><td>Senha fixa</td><td>AxiaCare, Thera, MedValor</td><td>Senha única por portal (armazenada no KV csv-config)</td></tr>
<tr><td>Login individual</td><td>Unimed, Unihealth, ICDS, 2iM</td><td>E-mail + senha, com fluxo de solicitação e aprovação</td></tr>
<tr><td>Sessão individual obrigatória</td><td>NFS-e AxiaCare</td><td>Hub Auth + <code>X-Auth-Token</code>; sessão compartilhada é recusada</td></tr>
<tr><td>Login individual da aplicação</td><td>CMM</td><td>E-mail + senha, sessão e permissões geridas pelo próprio CMM</td></tr>
<tr><td>Login individual da aplicação</td><td>Themis™</td><td>Convite individual, e-mail, senha e TOTP pelo Supabase Auth; perfil ativo e autorização prévia</td></tr>
<tr><td>PIN local</td><td>Deck™</td><td>PIN 4 dígitos (SHA-256 no localStorage)</td></tr>
</tbody>
</table>
<p class="section-desc">Script client-side: <code>hub-auth.js</code> (v2.5.0, com slot de montagem <code>#hub-auth-slot</code> / <code>data-hub-auth-theme="dark"</code> para o widget de logout) incluído em toda página protegida via <code>&lt;script src="/scripts/hub-auth.js" data-portal="{id}"&gt;</code>. Painel Admin: <code>hub.grupocsv.com/admin/</code> (18 abas em 7 seções: Geral, Links e Páginas, Deck, Infraestrutura, Comunicação, Conteúdo e Sistema; inclui a Central de Assets e, em Links e Páginas, a Central de Links e as Páginas Públicas).</p>
</div>

<!-- 11. REPOSITORIOS -->
<div class="frame">
<h2 class="section-title">11. Repositórios e Deploy</h2>
<table class="infra-table">
<thead><tr><th>Repositório</th><th>Conteúdo</th><th>Deploy</th></tr></thead>
<tbody>
<tr><td><code>grupocsv/hub</code></td><td>Frontend: VitePress + HTML + portais + compliance + admin + deck</td><td>GitHub Pages (Actions)</td></tr>
<tr><td><code>grupocsv/backend</code></td><td>Workers e serviços do backend, incluindo csv-documents, nfse-api, nfse-emitter, D1, R2, filas e monitores</td><td>Workflows protegidos + Wrangler e serviços persistentes controlados</td></tr>
<tr><td><code>grupocsv/csv-open-pages</code></td><td>Worker + admin do Open Pages</td><td>Wrangler (manual)</td></tr>
<tr><td><code>grupocsv/tnumm</code></td><td>CMM: WebApp, API, pipeline de ingestão e documentação</td><td>GitHub Actions + Wrangler</td></tr>
<tr><td><code>axiacare/themis</code></td><td>Themis™: WebApp, Worker, Workflow, schema e documentação</td><td>GitHub Actions + Wrangler</td></tr>
<tr><td><code>grupocsv/discovery</code></td><td>Discovery™ (diagnóstico estratégico OPSS)</td><td>Manus (auto-deploy)</td></tr>
<tr><td><code>grupocsv/deck</code></td><td>Deck™ (Cloudflare Pages)</td><td>Cloudflare Pages (auto)</td></tr>
<tr><td><code>grupocsv/deck-csv</code></td><td>Deck MCP Server</td><td>Wrangler (manual)</td></tr>
<tr><td><code>grupocsv/extensio</code></td><td>Extensio MCP Server</td><td>Wrangler (manual)</td></tr>
<tr><td><code>grupocsv/ecc</code></td><td>Extensio Command Center</td><td>Manus (auto-deploy)</td></tr>
<tr><td><code>grupocsv/spectra-core</code></td><td>Spectra Core</td><td>Wrangler (manual)</td></tr>
<tr><td><code>grupocsv/relay</code></td><td>Relay™</td><td>Manus (auto-deploy)</td></tr>
<tr><td><code>guicthome/slides-worker</code></td><td>Slides Worker</td><td>Wrangler (manual)</td></tr>
<tr><td><code>thera-tech/navia</code></td><td>Navia (Gestão de Linhas de Cuidado)</td><td>Manus (auto-deploy)</td></tr>
<tr><td><code>thera-tech/spectra</code></td><td>Spectra AI</td><td>Manus (auto-deploy)</td></tr>
<tr><td><code>thera-tech/agent-context-bridge</code></td><td>Agent Context Bridge (ACB)</td><td>Wrangler (manual)</td></tr>
</tbody>
</table>

<h3 class="subsection-title">Pipeline de Deploy (Hub)</h3>
<p class="section-desc">Push na <code>main</code> dispara dois workflows: (1) Build VitePress + copia módulos estáticos + deploy GitHub Pages; (2) Sincroniza conteúdo para R2 <code>hub-csv-knowledge</code> e re-indexa o AI Search.</p>
</div>

<!-- 12. ASSETS -->
<div class="frame">
<h2 class="section-title">12. Assets Visuais</h2>
<p class="section-desc">Repositório centralizado de assets em <code>assets.grupocsv.com</code> (Cloudflare R2 + Worker csv-assets). O catálogo é o <code>manifest.json</code> (schema 2.0.0): <strong>476 assets</strong>, 44 marcas com arquivos (45 no cadastro de marcas), 8 categorias e 5 grupos. Contagem conferida em 28/10/2026 no manifesto e em <code>/api/meta</code>.</p>
<p class="section-desc">Nenhuma URL publicada muda. Correções de marca, categoria, descrição ou transparência ficam em campos novos, com o valor anterior em <code>legacy</code>, e os filtros antigos continuam funcionando. Exemplo: Gabi passou a ser exibida como Gabi Care, e <code>brand=gabi</code> segue retornando os seus 3 arquivos.</p>
<table class="infra-table">
<thead><tr><th>Grupo</th><th>Assets</th><th>Marcas em Destaque</th></tr></thead>
<tbody>
<tr><td>Grupo CSV e Marcas Próprias</td><td>278</td><td>Grupo CSV (94), Thera® (56), MedValor® (53), AxiaCare® (37), Gabi Care (20)</td></tr>
<tr><td>Clientes e Instituições Parceiras</td><td>100</td><td>Unimed Governador Valadares (34), Escritório de Valor em Saúde (16), 2iM (14), Caminhos Brilhantes (14), Unihealth GV (12), ICDS (8)</td></tr>
<tr><td>Pessoas e Projetos Pessoais</td><td>52</td><td>Guilherme Thomé (41)</td></tr>
<tr><td>Sistema Unimed</td><td>29</td><td>—</td></tr>
<tr><td>Terceiros</td><td>17</td><td>—</td></tr>
<tr><td><strong>Total</strong></td><td><strong>476</strong></td><td>12 marcas em destaque (399 assets) e 32 demais marcas (77)</td></tr>
</tbody>
</table>
<table class="infra-table">
<thead><tr><th>Endpoint</th><th>Uso</th></tr></thead>
<tbody>
<tr><td><code>/api/search</code></td><td>Busca por <code>q</code> (sem distinção de acentos; acento na URL deve ir codificado, ex.: <code>sa%C3%BAde</code>) e filtros <code>brand</code>, <code>category</code>, <code>format</code>, <code>orientation</code>, <code>polarity</code>, <code>transparent</code>, <code>use_case</code>, <code>purpose</code>, <code>asset_type</code>, <code>review_status</code>, <code>brand_group</code>, <code>parent_brand</code>. Até 200 por página (<code>limit</code>, <code>offset</code>). <code>fields=all</code> inclui os campos v2.</td></tr>
<tr><td><code>/api/meta</code></td><td>Totais por marca, categoria, formato, finalidade, tipo e grupo.</td></tr>
<tr><td><code>/api/brands/:brand</code></td><td>Assets de uma marca; aceita também o nome anterior da marca.</td></tr>
<tr><td><code>/manifest.json</code></td><td>Catálogo completo; cache de 5 minutos, com resposta 304 quando não mudou.</td></tr>
</tbody>
</table>
<table class="infra-table">
<thead><tr><th>Entidade</th><th>Cor Principal</th></tr></thead>
<tbody>
<tr><td>Grupo CSV</td><td>#196396 (azul) + #2DBF7F (verde)</td></tr>
<tr><td>AxiaCare®</td><td>#196396 (azul)</td></tr>
<tr><td>MedValor®</td><td>Azul + Laranja</td></tr>
<tr><td>Thera®</td><td>#6B5B95 (roxo)</td></tr>
<tr><td>Unimed GV</td><td>#00995d (verde)</td></tr>
<tr><td>Unihealth GV</td><td>#013d19 (verde escuro)</td></tr>
</tbody>
</table>
<p class="section-desc">Consulta visual: aba <strong>Central de Assets</strong> do Painel Admin (cards das marcas em destaque, catálogo com busca e filtros, cópia de URL e referência de cada arquivo, abas Qualidade e Reconciliação). A tela é somente leitura.</p>
<div class="resource-grid">
<a class="resource-btn secondary" href="/_infra/csv-core/identity-system">Sistema de Identidade Visual</a>
<a class="resource-btn secondary" href="/_infra/csv-core/assets">Central de Assets</a>
</div>
</div>

<!-- 13. DEFINIÇÕES E MANDATOS -->
<div class="frame">
<h2 class="section-title">13. Definições e Mandatos</h2>
<p class="section-desc">Documentos fundacionais que definem o Grupo CSV, suas empresas e parceiros.</p>
<div class="resource-grid">
<a class="resource-btn" href="/_infra/csv-core/definition">Definições Canônicas</a>
<a class="resource-btn" href="/_infra/csv-core/founder">Perfil do Fundador</a>
<a class="resource-btn" href="/_infra/linhas-editoriais-grupo-csv">Linhas Editoriais do Grupo CSV</a>
</div>

<div class="empresa-block" style="border-top: none; margin-top: 16px; padding-top: 0;"><div class="empresa-header"><img src="https://assets.grupocsv.com/logos/axiacare/horizontal-positivo.svg" alt="AxiaCare" class="theme-logo--light"><img src="https://assets.grupocsv.com/logos/axiacare/horizontal-negativo.svg" alt="AxiaCare" class="theme-logo--dark"><h4>AxiaCare® — Consultoria e Governança Clínica</h4></div><div class="resource-grid"><a class="resource-btn axia" href="/_infra/axiacare/mandate">Mandato AxiaCare</a></div></div>
<div class="empresa-block"><div class="empresa-header"><img src="https://assets.grupocsv.com/logos/medvalor/horizontal-positivo-laranja.svg" alt="MedValor" class="theme-logo--light"><img src="https://assets.grupocsv.com/logos/medvalor/horizontal-negativo-verde-laranja.svg" alt="MedValor" class="theme-logo--dark"><h4>MedValor® — Educação e Capacitação</h4></div><div class="resource-grid"><a class="resource-btn medvalor" href="/_infra/medvalor/mandate">Mandato MedValor</a></div></div>
<div class="empresa-block"><div class="empresa-header"><img src="https://assets.grupocsv.com/logos/thera/horizontal-positivo-roxo.svg" alt="Thera" class="theme-logo--light"><img src="https://assets.grupocsv.com/logos/thera/horizontal-negativo-roxo.svg" alt="Thera" class="theme-logo--dark"><h4>Thera® — Desenvolvimento de Software e Tecnologia</h4></div><div class="resource-grid"><a class="resource-btn thera" href="/_infra/thera/mandate">Mandato Thera</a></div></div>
</div>

<!-- 14. RECURSOS TRANSVERSAIS -->
<div class="frame">
<h2 class="section-title">14. Recursos Transversais</h2>
<div class="resource-grid tri">
<a class="resource-btn secondary" href="/_infra/links-e-paginas">Links e Páginas (Visão Unificada)</a>
<a class="resource-btn secondary" href="/_infra/public-pages">Páginas Públicas (Open Pages)</a>
<a class="resource-btn secondary" href="/compliance/">Central de Compliance</a>
<a class="resource-btn secondary" href="/_infra/standards/footer">Padrão de Footer</a>
<a class="resource-btn secondary" href="/_infra/archive/">Arquivo de Páginas</a>
<a class="resource-btn secondary" href="https://github.com/grupocsv/hub" target="_blank">Repositório GitHub</a>
<a class="resource-btn secondary" href="/_infra/csv-core/playbook-hub">Playbook Hub</a>
</div>
</div>

<!-- FOOTER -->
<div style="text-align:center; margin-bottom:24px;">
<a href="/" style="display:inline-flex; align-items:center; gap:8px; padding:10px 24px; border-radius:10px; background:#196396; color:white; text-decoration:none; font-weight:600; font-size:0.9rem; transition:all 0.2s;">← Voltar ao Hub</a>
</div>

<div class="page-footer">
<strong>Grupo CSV — Infraestrutura do Ecossistema</strong>
<div class="small">© 2026 Grupo CSV. Cuidados em Saúde com Valor. Todos os direitos reservados.</div>
</div>
</div>

<script setup>
import { onMounted } from 'vue'

onMounted(() => {
  const btn = document.getElementById('copy-md-btn')
  if (!btn) return
  btn.addEventListener('click', () => {
  const md = `# Infraestrutura do Ecossistema Grupo CSV

Índice canônico da infraestrutura documentada do Grupo CSV. Consolida componentes verificados e suas fontes primárias; não substitui a verificação do runtime. Base histórica do inventário: 7 de outubro de 2026 — NFS-e AxiaCare v3.2 com emissão controlada em produção.

Atualização Fiscal de 31 de Outubro de 2026: API NFS-e 4.0.0, autenticação 4.2.0, MCP e emissor privado publicados; migrações fiscais 0004 a 0009 aplicadas. Emissão v2 desabilitada, AxiaCare, TheraTech e MedValor em pending_configuration, legado preservado e nenhuma operação fiscal real nesta publicação. A nova [área NFS-e Grupo CSV](https://hub.grupocsv.com/grupo-csv/nfse/) foi publicada no GitHub Pages e teve seus arquivos conferidos; o [endpoint MCP](https://nfse-mcp.grupocsv.com/mcp) está publicado. Consulte o [manual e as condições de ativação](/_infra/manuais/nfse-grupo-csv). Esta nota atualiza somente a frente fiscal.

---

## 1. Produtos Digitais

| Produto | Funcao | URL | Hospedagem |
|---|---|---|---|
| Compass™ | Publicacoes estrategicas | hub.grupocsv.com/compass/ | GitHub Pages (VitePress) |
| Signal™ | Boletim semanal de inteligencia | hub.grupocsv.com/signal/ | GitHub Pages (VitePress) |
| CMM | Catalogo versionado de materiais e medicamentos | cmm.grupocsv.com | Cloudflare Worker + Assets |
| Themis™ | Suporte técnico médico jurídico. | themis.grupocsv.com | Cloudflare Worker + Workflows + R2 + Supabase |
| Deck™ | Painel de contexto ativo | deck.grupocsv.com | Cloudflare Pages |
| Relay™ | Mensagens institucionais padronizadas | relay.axcare.com.br | Manus (React + TS + Tailwind) |
| RTAV™ | Referencial Tecnico de Avaliacao por Valor | rtav.axcare.app | Manus (React + TS + Tailwind) |
| Panta™ | Omnisearch federado | panta.grupocsv.com | VPS-CSV (FastAPI + Cloudflare Tunnel) |
| Panta v2 documental | Pesquisa textual autorizada da Central; API/MCP validados, busca habilitada nesta versão do Hub | /_infra/ferramentas/panta-v2 | VPS-CSV, Docker isolado e SQLite privado; acesso interno pelo csv-documents |
| Central de Documentos | Catalogo documental privado e multi-tenant | hub.grupocsv.com/documentos/ | GitHub Pages + Cloudflare Worker, D1, R2 privado e Queue |
| NFS-e AxiaCare | Emissao controlada de NFS-e com previa oficial, aprovacao pelo valor liquido, DANFSe NT 008/2026 e integracao de agentes | hub.grupocsv.com/axia/nota-fiscal.html | GitHub Pages + Worker nfse-api + D1 csv-hub + R2 privado + emissor privado na VPS-CSV |
| NFS-e Grupo CSV | Área multiempresa com navegação para celular e desktop; emissão v2 desabilitada e legado preservado | https://hub.grupocsv.com/grupo-csv/nfse/ e https://nfse-mcp.grupocsv.com/mcp | GitHub Pages, API privada, MCP e emissor privado |
| Discovery™ | Diagnostico estrategico para OPSS | discovery.axcare.app | Manus (React + TS + Tailwind) |

Manuais operacionais: [Central de Documentos](/_infra/manuais/central-documentos), [Panta v2](/_infra/manuais/panta-v2), [MCP Extensio](/_infra/manuais/mcp-extensio), [NFS-e AxiaCare](/_infra/manuais/nfse-axiacare) e [NFS-e Grupo CSV](/_infra/manuais/nfse-grupo-csv). O estado de ativação, os limites e as fontes técnicas constam nas páginas correspondentes.

---

## 2. Backend Serverless (Cloudflare Workers)

### Workers do Hub CSV

| Worker | Rota / Dominio | Bindings | Funcao |
|---|---|---|---|
| csv-gateway | api.grupocsv.com/* | D1: csv-hub, Secrets | API gateway central |
| csv-auth | csv-auth.guilherme-thom.workers.dev | D1: csv-hub, KV: csv-config, Secret | Autenticacao e sessoes (v4.1.0) |
| csv-ai | csv-ai.guilherme-thom.workers.dev | D1: csv-hub, Secret | Assistente IA contextual |
| csv-data | csv-data.guilherme-thom.workers.dev | D1: csv-hub, KV: csv-config | Dados e configuracoes |
| csv-cron | csv-cron.guilherme-thom.workers.dev | D1: csv-hub, KV: csv-config, Secret | Tarefas agendadas (v2.1) |
| csv-email | csv-email.guilherme-thom.workers.dev | Secret: RESEND_API_KEY | E-mail + submissions |
| csv-mail | mail-api.grupocsv.com/* | D1: csv-hub, Secrets | E-mail agentico (templates) |
| csv-webhook | csv-webhook.guilherme-thom.workers.dev | Secret | Webhooks |
| csv-propostas | csv-propostas.guilherme-thom.workers.dev | R2: csv-propostas, Secret | Propostas comerciais |
| csv-assets | assets.grupocsv.com/* | R2: csv-open-pages | Servico de assets estaticos |
| csv-open-pages | open.grupocsv.com/* | KV: csv-open-pages, R2: csv-open-pages | Paginas publicas com toggle |
| csv-links | csv.online/*, www.csv.online/*, links-api.grupocsv.com | D1: csv-links, KV: rotas publicadas, Service Binding: csv-auth; Cron diario 09:00 UTC e Cron a cada 5 minutos (link blog no post mais recente) | Central de Links: links curtos rotativos e estaticos e API administrativa do Admin |
| csv-documents | documentos-api.grupocsv.com | Service Binding: csv-auth, D1: csv-documents, R2: csv-documents-private, Queue; integração Panta v2 validada por API/MCP | Control plane privado e multi-tenant da Central de Documentos |
| csv-documents-monitor | Cron Trigger; sem rota publica | D1: csv-documents, APIs de observabilidade e notificacao | Monitor independente do Worker, Queue, DLQ, processador e ClamAV |

### Workers de Produtos

| Worker | Rota / Dominio | Bindings | Funcao |
|---|---|---|---|
| deck-vision | deck-vision.guilherme-thom.workers.dev | Secret: OPENAI_API_KEY | Analise visual Deck (GPT-4o) |
| decks-worker | decks.grupocsv.com/* | R2: decks | Geracao e armazenamento de PPTX |
| tnumm | cmm.grupocsv.com/* | D1: tnumm-control, R2: tnumm-evidence | WebApp, API e atualizacao governada do CMM |
| themis | themis.grupocsv.com/* | Workflow: themis-processing, R2: themis-private, Supabase, Workers AI e AI Gateway themis-generation | WebApp interno para análise documental e processamento durável; piloto limitado a dados sintéticos, com casos classificados como restricted bloqueados |
| tea-dataset-api | tea-dataset-api.guilherme-thom.workers.dev | D1: csv-hub, Secrets | Backend TEA |
| thera-contact | api.thera.tech/* | Secrets | Formulario de contato Thera |

### Workers de Agentes e Automacoes

| Worker | Rota / Dominio | Bindings | Funcao |
|---|---|---|---|
| whatsapp-webhook | webhook.grupocsv.com/* | D1: whatsapp-brain | Webhook WhatsApp (WABA) |
| extensio-mcp | extensio-mcp.guilherme-thom.workers.dev | D1: csv-hub, D1: whatsapp-brain, Service Binding: csv-documents, Secrets | MCP Server Extensio, incluindo operação tenant-aware da Central de Documentos |
| extensio-daily-pipeline | extensio-daily-pipeline.guilherme-thom.workers.dev | Secrets | Pipeline diario Extensio |
| agent-context-bridge | agent-context-bridge.guilherme-thom.workers.dev | Secrets: SUPABASE_URL, SUPABASE_KEY | MCP de contexto entre agentes (ACB) |
| manus-webhook | manus-webhook.guilherme-thom.workers.dev | Secrets | Receptor de webhooks do Manus |
| resend-webhook | resend-webhook.guilherme-thom.workers.dev | Secrets | Webhook Resend para Supabase |

### Workers Externos (Criale, CRT, Digital Deck)

| Worker | Rota / Dominio | Funcao |
|---|---|---|
| criale-ai | criale-ai.guilherme-thom.workers.dev | IA para Criale |
| criale-todo | criale-todo.guilherme-thom.workers.dev | Tarefas Criale |
| criale-core | criale-core.guilherme-thom.workers.dev | MCP Server do Criale Core |
| crt | crt.guilherme-thom.workers.dev | CRT |
| digital-deck-api | digital-deck-api.guilherme-thom.workers.dev | API de leads, gates e campanhas |

### Workers de Saude e Dados

| Worker | Rota / Dominio | Bindings | Funcao |
|---|---|---|---|
| nfse-api | api.grupocsv.com/nfse/* | Service Binding: csv-auth; D1: csv-hub; R2: nfse-pdfs | API NFS-e 4.0.0: legado AxiaCare preservado e plataforma multiempresa publicada, com emissão v2 desabilitada; cancelamento desabilitado e substituição indisponível |

---

## 3. Bancos de Dados (D1 e Supabase)

### Cloudflare D1

| Banco | ID | Tamanho | Tabelas | Uso |
|---|---|---|---|---|
| csv-hub | 6fac03eb-4c71-40d5-8edf-7fb0f2e27d37 | aproximadamente 0,9 MB | 48 | Hub principal, incluindo autenticacao, logs e control plane da NFS-e v3 |
| whatsapp-brain | db907899-3b4d-43b3-b2d4-f429bad2a88a | 98 MB | 4 | Cerebro do WhatsApp (Extensio) |
| ccrt | 8adfc2da-379f-4983-a19c-4d089b5e0fdc | 52 KB | - | CRT |
| tnumm-control | a42b50a8-0665-43f6-a243-f77c01e7fe2c | - | - | Controle operacional, sessoes e auditoria do CMM |
| csv-documents | 2e36c57f-1ab0-457b-ae1e-442168435b34 | - | - | Fonte de verdade da Central de Documentos |

### Supabase Postgres

| Projeto | Referencia | Regiao | Uso |
|---|---|---|---|
| themis | hstoxemjhpdltzwrmbkf | sa-east-1 | Autenticacao, perfis, RLS, casos, evidencias e auditoria da Themis™ |

### Tabelas Fiscais do csv-hub

Legado em leitura: nf_tomadores, nf_servicos, nf_solicitacoes e nf_dados_bancarios.

NFS-e v3: nfse_profiles, nfse_profile_versions, nfse_roles, nfse_requests, nfse_request_snapshots, nfse_approvals, nfse_operations, nfse_idempotency, nfse_documents, nfse_events e nfse_audit.

---

## 4. Key-Value Store (KV) e Object Storage (R2)

### KV Namespaces

| Namespace | ID | Uso |
|---|---|---|
| csv-config | dc02d334d6e04075a7adf7e801e86d7e | Senhas de portais, webhooks, configuracoes |
| csv-open-pages | 7a21d052398e4724aabb3d3c62372d12 | Metadados de paginas publicas (Open Pages) |
| spectra-config | 0efd99edc8b1423fb1362799afaf6c7d | Configurações do Spectra |
| spectra-sessions | 7babc11357234bb18c89510be68373c8 | Sessões do Spectra |
| csv-open-auth | 2818feaed1f94c24b51328d8a4171669 | Tokens de autenticação Open Pages |
| extensio-mcp-anthropic-oauth | 8c10d07b261942ecbbced1853a9834d7 | OAuth tokens Extensio MCP (Anthropic) |
| hub-unimedgv-kv | d5f5d3f2a5644b3e96a3f81e50aaaf35 | Dados do portal Unimed GV |
| cooperados-api-keys | dd3b5c7794764d68bd0c49bb8578f171 | Chaves de API do sistema de cooperados |

### R2 Buckets

| Bucket | Dominio Publico | Uso |
|---|---|---|
| csv-propostas | propostas.axcare.com.br | Propostas comerciais (PDF) |
| hub-csv-knowledge | - | Base vetorial para AI Search (191 objetos) |
| csv-open-pages | - | Open Pages + Assets estaticos |
| decks | decks.grupocsv.com | Apresentacoes PPTX geradas |
| csv-assets | assets.grupocsv.com | Assets visuais (logos, imagens, criativos) |
| vps-csv-backups | - | Backups criptografados da VPS-CSV (Restic) |
| tnumm-evidence | Privado | Arquivos oficiais, manifestos e evidencias de processamento do CMM |
| themis-private | Privado | Documentos originais, intermediarios e exportacoes da Themis™ |
| csv-documents-private | Privado | Originais e derivados da Central; acesso somente pelo control plane autorizado |
| nfse-pdfs | Privado | PDFs fiscais da NFS-e AxiaCare; entrega exclusiva pela API autenticada |

### Queues da Central de Documentos

| Recurso | Funcao |
|---|---|
| csv-documents-jobs | Transporte assincrono de jobs com IDs opacos |
| csv-documents-jobs-dlq | Falhas esgotadas e recuperacao auditada |

A sincronização Panta v2 reutiliza jobs, outbox e Queue existentes, sem criar outro acervo. O cron do Worker reconcilia revisões do D1 a cada cinco minutos, além da fila e do processamento. Os testes produtivos pela Central/Extensio passaram nos cinco tenants, com isolamento, políticas, troca de versão, exclusão e reconstrução de documento. Esta versão do Hub habilita a busca após essa validação; a sessão humana permanece não aferida. Ao encerrar a validação em 16/09/2026, os cinco canários estavam excluídos logicamente, com consulta 404 e busca sem resultados. Consulte [versões, evidências e limites da verificação](/_infra/ferramentas/panta-v2#disponibilidade).

---

## 5. Dominios e DNS

### Zonas Cloudflare

grupocsv.com (8a8f9adb4965260df64447c732f9ebbd), guithome.com.br (63a6c58d3f7aec9fa79be5fc0bb4b7be), axcare.com.br (2a2af254f84a3dbf588e4c7f3a0a3c8e), axcare.app (57f5f50766ac9713f8682d16d53331fb), axcare.ai (246edfbaeffc09b741a1bb2e830d52a9), thera.tech (3fdeeb868c665ec33947eb6b51be75b8), thera.med.br (c0c702aabca32d3c57e1718eade9f2f0), theramed.ai (013c68695048d30445273ade3e5f4ac4), medvalor.med.br (25823a280daf10098aadfc42904e4f85), unimedgv.com

### Subdominios Principais

| Subdominio | Destino | Funcao |
|---|---|---|
| hub.grupocsv.com | grupocsv.github.io | Hub principal (GitHub Pages) |
| api.grupocsv.com | Worker csv-gateway | API gateway |
| api.grupocsv.com/nfse/* | Worker nfse-api | API privada de NFS-e, com legado AxiaCare preservado e v2 desabilitada; somente o health check geral é público |
| mail-api.grupocsv.com | Worker csv-mail | E-mail agentico |
| webhook.grupocsv.com | Worker whatsapp-webhook | Webhook WhatsApp |
| open.grupocsv.com | Worker csv-open-pages | Paginas publicas |
| csv.online, www.csv.online | Worker csv-links | Links curtos (Central de Links) |
| links-api.grupocsv.com | Worker csv-links | API administrativa da Central de Links |
| assets.grupocsv.com | Worker csv-assets | Assets estaticos |
| documentos-api.grupocsv.com | Worker csv-documents | API privada da Central de Documentos |
| documentos-processor.grupocsv.com | Processador isolado | Validacao, antivirus, extracao e derivados documentais |
| cmm.grupocsv.com | Worker tnumm | CMM - Catalogo de Materiais e Medicamentos |
| tnumm.grupocsv.com | Worker tnumm | Compatibilidade tecnica do CMM |
| themis.grupocsv.com | Worker themis | Themis™ - Suporte técnico médico jurídico. |
| deck.grupocsv.com | Cloudflare Pages | Deck |
| decks.grupocsv.com | Worker decks-worker | Geracao de PPTX |
| pay.grupocsv.com | Stripe | Checkout Criale |
| propostas.axcare.com.br | R2 public | Propostas PDF |
| relay.axcare.com.br | cname.manus.space | Relay |
| rtav.axcare.app | cname.manus.space | RTAV |
| api.thera.tech | Worker thera-contact | API Thera |
| thera.tech | cname.manus.space | Site Thera |
| spectra.thera.tech | cname.manus.space | Spectra AI |
| discovery.axcare.app | cname.manus.space | Discovery |
| hooks.grupocsv.com | Cloudflare Tunnel (VPS-CSV) | Webhook Receiver v2 |
| panta.grupocsv.com | Cloudflare Tunnel (VPS-CSV) | Panta |
| panta-v2.grupocsv.com | Cloudflare Tunnel → VPS-CSV 127.0.0.1:8092 | Serviço documental v2 publicado; API interna protegida, integração por Central/Extensio validada |
| claw.grupocsv.com | Cloudflare Tunnel (VPS Hostinger) | OpenClaw bilateral |
| n8n.grupocsv.com | Cloudflare Tunnel (VPS-CSV) | n8n (automacao de workflows) |
| hub.unimedgv.com | Worker hub-unimedgv | Open Pages Unimed GV |

---

## 6. Agentes de IA

| Agente | Funcao | Infraestrutura | Comunicacao |
|---|---|---|---|
| Manus | Agente principal: tarefas complexas, desenvolvimento, deploy, pesquisa | Sandbox isolado (Manus Cloud) | API Manus, Webhook, MCP |
| OpenClaw | Agente autonomo 24/7: WhatsApp (Extensio), heartbeat, cron jobs | VPS Hostinger (extensio-vps) | WhatsApp (WABA), API Manus |
| Claude | Agente de desenvolvimento: coding sessions locais | Claude Code (local) | Terminal, GitHub |
| Hermes | Agente auxiliar: execucao de tarefas delegadas | VPS Hostinger (Docker, Claude Haiku 4.5) | MCPs (Extensio, ACB, Deck) e ferramentas nativas |

Ponte de contexto (ACB): Worker agent-context-bridge com ferramentas MCP (log_activity, log_file, log_decision, get_recent_activities, get_project_context, search_activities).

Extensio MCP Server: Worker extensio-mcp com acesso a D1 (csv-hub, whatsapp-brain), AI Search, Notion, OpenAI, Gemini e a Central de Documentos por Service Binding. As ferramentas documentais exigem tenant explicito e credencial de servico revogavel; a API revalida os escopos. Pipeline diario via extensio-daily-pipeline. Manual técnico para agentes: [MCP Extensio](/_infra/manuais/mcp-extensio) (edição de 01/11/2026).
<h3 class="subsection-title">Memória de Longo Prazo (Hindsight Cloud)</h3>
<p class="section-desc">Vectorize.io Memory Bank (<code>hindsight_extensio</code>). 27 ferramentas MCP: retain, recall, reflect, mental models, directives, entities, documentos. Endpoint: <code>https://api.hindsight.vectorize.io/mcp/hindsight_extensio/</code>.</p>
<h3 class="subsection-title">VPS-CSV (Infraestrutura de Orquestração)</h3>
<p class="section-desc">GCP cloud-pc (35.231.90.205). Serviços: Webhook Receiver v2 (hooks.grupocsv.com), Telegram Bridge v3.0, Cloudflare Tunnel. 10 cron jobs monitorados via Healthchecks.io. 36 repositórios GitHub. Claude Code instalado. Backup criptografado (Restic → R2).</p>

---

## 7. AI Search (Busca Semantica)

Cloudflare AutoRAG indexa automaticamente todo o conteudo do Hub.

| Campo | Valor |
|---|---|
| Instancia | hub-csv |
| Bucket R2 | hub-csv-knowledge (191 objetos, 384 vetores) |
| Embedding | qwen3-embedding-0.6b (2048 tokens/chunk, 10% overlap) |
| AI Gateway | csv_ai_gateway |
| Sincronizacao | Automatica: push na main → GitHub Actions → R2 → re-index |

---

## 8. APIs e Servicos Externos

| Servico | Uso | Detalhes |
|---|---|---|
| Resend | E-mail transacional | Dominios: mail.grupocsv.com, icds.grupocsv.com, thera.tech, veritas.thera.tech, spectra.thera.tech |
| OpenAI | GPT-4o (deck-vision, varredura ortografica, csv-ai) | Via Cloudflare AI Gateway |
| Google Gemini | Extensio MCP, Daily Pipeline | API direta |
| Stripe | Pagamentos Criale | Checkout: pay.grupocsv.com, Webhook: Supabase |
| Supabase | Backend Criale + Repositorio clinico AxiaCare | Projetos: criale, axiacare |
| GitHub API | Changelog (csv-cron), deploy, sync R2 | GitHub Actions + API REST |
| Notion API | Extensio, Daily Pipeline, Dicionario Oficial | Via NOTION_TOKEN |
| Manus API | Criacao de tarefas, polling, webhooks | OpenClaw → Manus via extensio__manus_create_task |
| Cloudflare AI — Themis™ | Piloto Workers AI | AI Gateway themis-generation; somente dados sintéticos, com casos classificados como restricted bloqueados |

---

## 9. Comunicacao

### WhatsApp Business API (WABA)
O Extensio (OpenClaw) gerencia o WhatsApp do Grupo CSV via WABA. Webhook: webhook.grupocsv.com. Armazenamento: D1 whatsapp-brain. Templates Meta via Zapier MCP.

### E-mail
- csv-email (csv-email.guilherme-thom.workers.dev): E-mail generico + submissions
- csv-mail (mail-api.grupocsv.com): E-mail agentico com templates (Signal, relatorios, notificacoes)
- Dominio de envio: mail.grupocsv.com (Resend). Autenticacao csv-mail: Bearer token.
- Domínios adicionais de envio (Resend): icds.grupocsv.com, thera.tech, veritas.thera.tech, spectra.thera.tech

---

## 10. Autenticacao

| Tipo | Portais | Metodo |
|---|---|---|
| Senha fixa | AxiaCare, Thera, MedValor | Senha unica por portal (KV csv-config) |
| Login individual | Unimed, Unihealth, ICDS, 2iM | E-mail + senha, com fluxo de solicitacao e aprovacao |
| Sessao individual obrigatoria | NFS-e AxiaCare | Hub Auth + X-Auth-Token; sessao compartilhada e recusada |
| Login individual da aplicacao | CMM | E-mail + senha, sessao e permissoes geridas pelo proprio CMM |
| Login individual da aplicacao | Themis™ | Convite individual, e-mail, senha e TOTP pelo Supabase Auth; perfil ativo e autorizacao previa |
| PIN local | Deck | PIN 4 digitos (SHA-256 no localStorage) |

Script client-side: hub-auth.js (v2.5.0, slot #hub-auth-slot para o widget de logout). Painel Admin: hub.grupocsv.com/admin/ (18 abas em 7 seções: Geral, Links e Páginas, Deck, Infraestrutura, Comunicação, Conteúdo e Sistema; inclui a Central de Assets e, em Links e Páginas, a Central de Links e as Páginas Públicas).

---

## 11. Repositorios e Deploy

| Repositorio | Conteudo | Deploy |
|---|---|---|
| grupocsv/hub | Frontend: VitePress + HTML + portais + compliance + admin + deck | GitHub Pages (Actions) |
| grupocsv/backend | Workers e servicos, incluindo csv-documents, nfse-api, nfse-emitter, D1, R2, filas e monitores | Workflows protegidos + Wrangler e servicos persistentes controlados |
| grupocsv/csv-open-pages | Worker + admin do Open Pages | Wrangler (manual) |
| grupocsv/tnumm | CMM: WebApp, API, pipeline de ingestao e documentacao | GitHub Actions + Wrangler |
| axiacare/themis | Themis™: WebApp, Worker, Workflow, schema e documentacao | GitHub Actions + Wrangler |

Pipeline: push na main → (1) Build VitePress + deploy GitHub Pages; (2) Sync R2 + re-index AI Search.

---

## 12. Assets Visuais

Repositório centralizado em assets.grupocsv.com (Cloudflare R2 + Worker csv-assets). Catálogo: manifest.json (schema 2.0.0) com 476 assets, 44 marcas com arquivos (45 no cadastro), 8 categorias e 5 grupos. Contagem conferida em 28/10/2026 no manifesto e em /api/meta.

Nenhuma URL publicada muda. Correções de marca, categoria, descrição ou transparência ficam em campos novos, com o valor anterior em legacy, e os filtros antigos continuam funcionando (ex.: brand=gabi retorna os 3 arquivos hoje exibidos como Gabi Care).

| Grupo | Assets |
|---|---|
| Grupo CSV e Marcas Próprias | 278 |
| Clientes e Instituições Parceiras | 100 |
| Pessoas e Projetos Pessoais | 52 |
| Sistema Unimed | 29 |
| Terceiros | 17 |
| Total | 476 |

API: /api/search (q sem distinção de acentos, acento codificado na URL; filtros brand, category, format, orientation, polarity, transparent, use_case, purpose, asset_type, review_status, brand_group, parent_brand; limit até 200; fields=all), /api/meta, /api/brands/:brand, /manifest.json (cache de 5 minutos, 304 quando não mudou). Consulta visual: aba Central de Assets do Painel Admin (somente leitura).

| Entidade | Cor Principal |
|---|---|
| Grupo CSV | #196396 (azul) + #2DBF7F (verde) |
| AxiaCare® | #196396 (azul) |
| MedValor® | Azul + Laranja |
| Thera® | #6B5B95 (roxo) |
| Unimed GV | #00995d (verde) |
| Unihealth GV | #013d19 (verde escuro) |

---

## 13. Conta Cloudflare

| Campo | Valor |
|---|---|
| Nome | Guilherme Thome |
| Account ID | da0c29123f448f3c3892f784cd9f7cac |
| Workers Subdomain | guilherme-thom.workers.dev |

---

## 14. Contatos Oficiais

| Canal | Endereco |
|---|---|
| Grupo CSV | contato@grupocsv.com |
| Compliance | compliance@grupocsv.com |
| Guilherme Thome | guilherme@guithome.com.br |
`;
  navigator.clipboard.writeText(md).then(() => {
    btn.classList.add('copied')
    const origHTML = btn.innerHTML
    btn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg> Copiado!'
    setTimeout(() => {
      btn.classList.remove('copied')
      btn.innerHTML = origHTML
    }, 3000)
  }).catch(() => {
    const ta = document.createElement('textarea')
    ta.value = md
    document.body.appendChild(ta)
    ta.select()
    document.execCommand('copy')
    document.body.removeChild(ta)
    btn.classList.add('copied')
    const origHTML = btn.innerHTML
    btn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg> Copiado!'
    setTimeout(() => {
      btn.classList.remove('copied')
      btn.innerHTML = origHTML
    }, 3000)
  })
  })
})
</script>
