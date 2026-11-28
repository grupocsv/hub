# Data Set TEA: nota técnica

Como o Data Set TEA funcionava até novembro de 2026, por que mudou e o que é preciso para voltar a oferecê-lo a clientes. Esta pasta não é publicada: o GitHub Pages só copia pastas listadas no deploy, e `scripts/generate-manifest.py` ignora `_arquivo/`.

## O que era

Questionário do ICDS para coletar dados sobre o cuidado do Transtorno do Espectro Autista (TEA) em operadoras Unimed. Cada unidade preenchia oito seções e enviava o formulário; o ICDS consolidava e comparava as respostas.

Unidades cadastradas:

| Unidade | Código | Estado | Portal de login |
| --- | --- | --- | --- |
| Unimed Rio Verde | 110 | GO | `tea-110` |
| Unimed Ourinhos | 094 | SP | `tea-094` |
| Unimed Governador Valadares | 236 | MG | `tea-236` |

As oito seções: Profissionais, Pacientes, Tratamento, Prestadores, Pagamento, Judicialização, Fluxo assistencial, Governança e dados.

## Onde estava

- `hub.grupocsv.com/p/tea-dataset/` (GitHub Pages, desde 15/02/2026). É a versão guardada em `frontend/`.
- `open.grupocsv.com/tea-dataset/` (Open Pages, cópia de março de 2026, mesmo login). Retirada do ar em 28/11/2026; os arquivos foram guardados no bucket privado `portais-eventos-arquivo`, em `open-pages-arquivo/2026-11-28/tea-dataset/`.
- `hub.grupocsv.com/icds/tea-dataset.html` só redirecionava para `/p/tea-dataset/`. O card do portal do ICDS (`icds/extras.json`, `icds/tools.json`) apontava para `/p/tea-dataset/`.

## Como funcionava

Página única (`frontend/index.html`, HTML, CSS e JavaScript sem build), com três serviços na Cloudflare:

| Serviço | Uso pela página | Rotas |
| --- | --- | --- |
| `csv-auth` | Login por unidade: escolha da unidade e senha da unidade (sem e-mail individual). Devolve um token de sessão guardado em `sessionStorage` (`tea_auth_token`). | `POST /login` |
| `csv-email` | Gravação do envio no D1 e e-mail de cópia; notificação interna para guilherme@grupocsv.com com o link "Visualizar formulário". | `POST /submit` (exige token), `GET /view/{hash}` (sem login, pelo hash de 12 caracteres), `GET /submissions` (só tokens dos portais `icds`, `axiacare`, `thera` e `tea-*`) |
| `csv-ai` | Assistente de preenchimento (prompt próprio do Data Set, com exemplos por seção). | `POST /tea-chat` |

Outros detalhes:
- Rascunho salvo no navegador (`localStorage`) a cada alteração.
- Exportação do formulário em Excel (SheetJS) e PDF (jsPDF com AutoTable).
- Senhas das unidades: tabela `portal_passwords` do D1 `csv-hub`, lidas pelo `csv-auth` (lista `COMPANY_TENANTS`); aparecem na aba Senhas do admin do Hub, em "Data Sets".

## Dados

D1 `csv-hub`:

```sql
CREATE TABLE tea_submissions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  hash TEXT UNIQUE NOT NULL,
  unit_code TEXT NOT NULL,
  unit_name TEXT NOT NULL,
  version INTEGER NOT NULL DEFAULT 1,
  progress_pct INTEGER DEFAULT 0,
  form_data TEXT NOT NULL,      -- JSON com as oito seções
  submitted_at TEXT NOT NULL,
  submitted_by TEXT DEFAULT ""
);
```

Situação em 27/11/2026: um envio no total (Unimed Rio Verde, versão 1, 06/03/2026). Logins por unidade registrados em `access_logs` (tenants `tea-*`): último login com sucesso em 30/06/2026; uma tentativa sem sucesso em 07/10/2026.

## Primeira versão (março de 2026)

Antes desta versão houve outra, com login por usuário e organização, no serviço `tea-dataset-api` (Hono, JWT). Ela foi usada só em 02 e 03/03/2026 (13 logins, 3 formulários criados, 221 respostas gravadas) e deu lugar à versão por unidade em 06/03. Tabelas no D1 `csv-hub`: `tea_organizations`, `tea_users`, `tea_answers`, `tea_audit_logs`. Em 28/11/2026 as rotas dessa versão passaram a responder 410 (desativadas); os dados continuam no D1 e o código está em `workers/tea-dataset-api/legacy/` do repositório `backend`. O serviço ficou só com o leitor de comprovantes da página de reembolso da AxiaCare, que não faz parte do Data Set.

## Por que mudou

Em novembro de 2026 o Hub do Grupo CSV passou a ser de uso interno, atrás de uma porta de acesso, e os clientes deixaram de entrar nele. O Data Set TEA estava sem envios desde março e tinha três fragilidades para uso com clientes:

- **Login por unidade com senha compartilhada:** não havia e-mail individual, então não dava para saber quem de cada unidade preencheu ou consultou.
- **Cópias abertas:** a cópia em `open.grupocsv.com/tea-dataset/` mostrava, sem login, o formulário, as três unidades com os códigos e o rodapé com nome e registro profissional. A página do Hub também era pública, como todo o repositório.
- **Visualização pelo link:** `GET /view/{hash}` do `csv-email` abre um formulário enviado sem login, só com o hash de 12 caracteres do link.

Decisão de 28/11/2026: guardar a ferramenta no portal do ICDS dentro do Hub fechado, retirar a cópia aberta das Open Pages e manter esta nota para um desenvolvimento futuro.

## Para voltar a oferecer a clientes

O mínimo, antes de abrir para uma unidade de fora:

1. Login individual por e-mail, com convite por unidade (como o convidado do Painel TEA no `csv-open-auth`), no lugar da senha compartilhada por unidade.
2. Página servida só depois do login conferido no servidor, fora do Hub interno (por exemplo, um endereço próprio do cliente ou uma Open Page com portão no servidor).
3. Trocar o `GET /view/{hash}` por uma visualização que exija sessão, e restringir `GET /submissions` a quem administra o Data Set.
4. Separar os dados por cliente (unidade e operadora) e registrar quem enviou, quando e de onde.
5. Termo de uso e aviso de privacidade (LGPD) na entrada, com a finalidade da coleta.
6. Rever o assistente (`/tea-chat` do `csv-ai`): limite de uso por sessão e origem.

## Para reconstruir

1. Publicar `frontend/` num endereço novo e ajustar os três endereços de serviço no início do script (`AUTH_API`, `EMAIL_API`, `AI_ENDPOINT`).
2. Recriar as unidades (`UNITS` no script e `COMPANY_TENANTS`/`PORTAL_NAMES` no `csv-auth`) e as senhas em `portal_passwords`.
3. Trocar o link "Visualizar formulário" do `csv-email` para o endereço novo.
4. Os dados enviados até hoje ficam no D1 `csv-hub` (seção Dados).

## Situação em 28/11/2026

1. `open.grupocsv.com/tea-dataset/`: desativada nas Open Pages, com os arquivos guardados no bucket privado (religar é voltar o status para `active`).
2. `hub.grupocsv.com/p/tea-dataset/`: continua no Hub até a virada para a porta de acesso; depois passa para o portal do ICDS (`/icds/`), que só o Guilherme e a Naline abrem.
3. Os portais `tea-*` do `csv-auth` e a rota `/submit` do `csv-email` continuam como estão; o `csv-auth` não muda antes de 01/12/2026.
4. Os dados de `tea_submissions` e da primeira versão continuam no D1 `csv-hub`.
