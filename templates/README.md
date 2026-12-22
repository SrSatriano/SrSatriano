<a id="topo"></a>

<div align="center">

{{pic:banner.svg|Matheus Rodrigues Satriano: engenharia back-end, sistemas quant, IA local e cibersegurança por design}}

<br/><br/>

<a href="https://lhnnexus.com/pt"><img src="https://img.shields.io/badge/LHN_Nexus-lhnnexus.com-0d9488?style=for-the-badge&logo=vercel&logoColor=white" alt="LHN Nexus em lhnnexus.com" /></a>
<a href="https://srsatriano.github.io/portfolio-matheus-satriano/"><img src="https://img.shields.io/badge/Portf%C3%B3lio-interativo-0891b2?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfólio interativo" /></a>
<a href="https://github.com/SrSatriano?tab=repositories"><img src="https://img.shields.io/badge/Reposit%C3%B3rios-{{COUNT}}_p%C3%BAblicos-181717?style=for-the-badge&logo=github" alt="Repositórios no GitHub" /></a>
<a href="https://www.linkedin.com/in/matheus-rodrigues-satriano"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
<a href="mailto:matheussatriano@hotmail.com"><img src="https://img.shields.io/badge/E--mail-contato-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="E-mail" /></a>

<br/><br/>

<a href="#protocolos"><img src="https://img.shields.io/badge/Fundamentos-{{PROTO_COUNT}}_Protocolos_AppSec-0284c7?style=for-the-badge" alt="7 Protocolos de Engenharia e Cibersegurança" /></a>
<a href="#biblecinema"><img src="https://img.shields.io/badge/Novo-BibleCinemaOS_{{BC_VERSION}}-d97706?style=for-the-badge" alt="Novo: BibleCinemaOS Studio Pro" /></a>
<a href="#lhn-nexus"><img src="https://img.shields.io/badge/Ecossistema-LHN_Nexus-0d9488?style=for-the-badge" alt="Ecossistema LHN Nexus" /></a>
<a href="#cortalive"><img src="https://img.shields.io/badge/Em_produ%C3%A7%C3%A3o-CortaLive_Pro-db2777?style=for-the-badge" alt="Em produção: CortaLive Pro" /></a>

<br/><br/>

{{STATS}}

<br/><br/>

{{pic:terminal.svg|Terminal: Protocolos de engenharia Zero Trust, LHN Sovereign V90, BibleCinemaOS Studio Pro e CortaLive Pro}}

</div>

<br/>

<a id="sobre"></a>

## 👋 Sobre mim

Sou **Matheus Rodrigues Satriano**, graduando em **Ciência da Computação** e engenheiro de software focado em sistemas que exigem **controle, desempenho, segurança por design e clareza operacional**.

Minha base é back-end, mas atuo em toda a stack quando isso fortalece o produto: APIs, painéis web, motores de baixa latência, estúdios desktop nativos, apps Android, infraestrutura local, telemetria e IA executada perto dos dados. Hoje conduzo o **ecossistema LHN Nexus**, o **BibleCinemaOS Studio Pro** e o **CortaLive Pro**, além de manter **{{COUNT}} repositórios públicos** documentados em português.

| Área | Como isso vira código | Onde ver |
|---|---|---|
| 🛡️ **Cibersegurança & Governança** | Anti-Vibe Coding, contratos antes de código, OWASP (Web/API/LLM/MASVS), DPAPI, RLS e TDD com casos hostis | [Protocolos](#protocolos) · [BibleCinemaOS]({{BC_REPO}}) |
| ⚡ **Baixa latência** | C++20, Rust, SIMD/AVX-512, estruturas de dados, determinismo e benchmarks reproduzíveis | [Order Book](https://github.com/SrSatriano/ultra-low-latency-order-book-engine) · [AVX-512 Pricing](https://github.com/SrSatriano/avx512-options-pricing-engine) |
| 🧠 **IA local & Guardrails** | RAG offline, Ollama, servidor MCP, avaliação adversarial e camada determinística de validação | [Second Mind Vault](https://github.com/SrSatriano/local-rag-second-mind-vault) · [Hallucination Trap](https://github.com/SrSatriano/cognitive-bias-hallucination-trap) |
| 📈 **Mercado financeiro** | order book, precificação, Risk Engine + Kill-Switch, SMC, imposto na B3 e painéis operacionais | [LHN V90](https://github.com/SrSatriano/LHN-V90-IA) · [Tax-Loss B3](https://github.com/SrSatriano/tax-loss-harvesting-engine) |
| 🌐 **Produto web & Desktop** | Next.js 15, TypeScript, CSP/headers *fail-closed*, PySide6/Windows nativo e deploy com CI | [lhnnexus.com](https://lhnnexus.com/pt) · [Portfólio](https://srsatriano.github.io/portfolio-matheus-satriano/) |
| 🛠️ **Infraestrutura soberana** | Docker, Ansible, eBPF, GitOps e logs Zstd sem dependência obrigatória de nuvem | [logroute](https://github.com/SrSatriano/high-compression-log-router) · [Hypervisor AI](https://github.com/SrSatriano/hypervisor-ai-isolation) |

> [!TIP]
> **Princípio de engenharia:** se o problema não precisa sair da máquina, ele nasce local — e nada vai para produção sem **contrato formal, teste hostil e trilha de auditoria**.

---

<a id="protocolos"></a>

## 🛡️ Fundamentos de Engenharia, Cibersegurança & Governança

Todo projeto que construo ou audito segue um conjunto explícito de **{{PROTO_COUNT}} protocolos de domínio**, guiados por **Anti-Vibe Coding** (zero heurísticas cegas ou entregas *one-shot*), **Código Descartável sobre Contratos Imutáveis**, **TDD Estrito com Cenários de Abuso** e **Memórias Persistentes (`memorias/`)**.

<div align="center">

{{pic:protocols.svg|Protocolos de Engenharia, Cibersegurança e Governança em 7 domínios e pipeline de 5 fases}}

</div>

<br/>

{{PROTOCOLS_TABLE}}

<details>
<summary><b>⚙️ Pipeline de 5 Fases & Governança Viva (<code>memorias/</code>)</b></summary>

<br/>

| Fase | Disciplina aplicada | Critério de saída |
|:---:|---|---|
| **01** | **Contratos & Esqueleto Primeiro** | Árvore de arquivos, interfaces, DTOs, schemas de validação e fronteiras de segurança aprovados antes da lógica |
| **02** | **Blindagem, TDD & Testes de Abuso (Red)** | Testes unitários, concorrência e ataques simulados (XSS, cross-tenant, double-spend, `NaN`, path traversal) falhando de forma limpa |
| **03** | **Implementação Defensiva (Green)** | Código explícito com *guard clauses*, *early returns*, menor privilégio e zero `catch` silenciado até a suíte ficar verde |
| **04** | **Clean Code, Performance & Hardening** | Refatoração SOLID/KISS, linters/typecheck/SAST, auditoria de logs/segredos e conformidade de acessibilidade |
| **05** | **Sincronização de Memórias (`memorias/`)** | Atualização de `01_historico_atualizacoes.md`, `02_backlog_melhorias.md` e `03_arquitetura_e_historia.md` |

</details>

---

<a id="biblecinema"></a>

## 🎬 BibleCinemaOS Studio Pro

<div align="center">

<a href="{{BC_SITE}}">{{pic:biblecinema.svg|BibleCinemaOS Studio Pro: estúdio desktop nativo para Windows com 8 mundos, MCP e segurança desktop auditada}}</a>

<br/><br/>

<a href="{{BC_SITE}}"><img src="https://img.shields.io/badge/P%C3%A1gina_oficial-ES_%7C_EN_%7C_PT-d97706?style=for-the-badge&logo=githubpages&logoColor=white" alt="Página oficial do BibleCinemaOS Studio Pro" /></a>
<a href="{{BC_INSTALLER}}"><img src="https://img.shields.io/badge/Instalador_Windows-{{BC_VERSION}}_.exe-0284c7?style=for-the-badge&logo=windows&logoColor=white" alt="Baixar instalador Windows do BibleCinemaOS Studio Pro" /></a>
<a href="{{BC_MANUAL_PT}}"><img src="https://img.shields.io/badge/Manual_PDF-PT_(22_p%C3%A1gs)-16a34a?style=for-the-badge" alt="Manual oficial em português" /></a>
<a href="{{BC_NOTES}}"><img src="https://img.shields.io/badge/Release_%26_SHA--256-{{BC_VERSION}}-181717?style=for-the-badge&logo=github" alt="Notas da versão e hashes SHA-256" /></a>

</div>

**Software de estúdio desktop nativo para Windows (10/11)** voltado à produção de séries e episódios de cinema bíblico — do roteiro estruturado à entrega em **16:9, 9:16 e DaVinci Resolve (OTIO)**, com interface 100% em **Espanhol, Inglês e Português**.

| Pilar | O que entrega na {{BC_VERSION}} |
|---|---|
| 🎥 **Produção completa** | 8 mundos temáticos, **Modo Simple** (história → proposta → filme com aprovação única de custo), trilha composta no PC e ferramentas livres integradas (Blender, Krita, Natron, OpenToonz, FreeMoCap) |
| 🤖 **IA flexível & MCP** | Funciona sem chave de API via servidor **MCP** (assistente de IA), copiar/colar, **Ollama local** ou Google Gemini/Flow |
| 🔒 **Hardening Desktop (P-06)** | Chaves cifradas pelo **Windows DPAPI** (e enviadas via header `x-goog-api-key`, nunca na URL), bloqueio de **Path Traversal (`../`)** em projetos e previews, upload restrito com `nosniff`, sandbox HTML/SVG e **SHA-256** nos releases |
| ⚡ **Performance & A11y** | Inicialização do back-end **~4x mais rápida** (~13,8 s → ~3,6 s), contraste mínimo **WCAG 4.5:1** e nomes acessíveis auditados em 35 campos |

---

<a id="lhn-nexus"></a>

## 🌐 Ecossistema LHN Nexus

<div align="center">

<a href="https://lhnnexus.com/pt">{{pic:lhn-nexus.svg|Ecossistema LHN Nexus: LHN Holding, LHN Finance, Nexus CRM e CortaLive Pro}}</a>

<br/><br/>

<a href="https://lhnnexus.com/pt"><img src="https://img.shields.io/badge/Visitar-lhnnexus.com-0d9488?style=for-the-badge&logo=vercel&logoColor=white" alt="Visitar lhnnexus.com" /></a>
<a href="https://lhnnexus.com/pt/finance"><img src="https://img.shields.io/badge/LHN-Finance-0284c7?style=for-the-badge" alt="LHN Finance" /></a>
<a href="https://lhnnexus.com/pt/nexus"><img src="https://img.shields.io/badge/Nexus-CRM-7c3aed?style=for-the-badge" alt="Nexus CRM" /></a>
<a href="https://lhnnexus.com/pt/cortalive"><img src="https://img.shields.io/badge/CortaLive-Pro-db2777?style=for-the-badge" alt="CortaLive Pro" /></a>

</div>

O **LHN Nexus** é o portal que reúne as frentes de produto do grupo LHN em uma única experiência, publicada em **[lhnnexus.com](https://lhnnexus.com/pt)**. O lançamento oficial está marcado para **15 de fevereiro de 2027, às 00h (horário de Brasília)**; até lá, o site opera como vitrine pública em modo *fail-closed*.

| Frente | O que entrega | Status |
|---|---|---|
| 🏛️ **[LHN Holding](https://lhnnexus.com/pt)** | visão institucional do grupo, pilares e governança das frentes | vitrine publicada |
| 📊 **[LHN Finance](https://lhnnexus.com/pt/finance)** | mesa analítica com simuladores de alocação, dividendos e risco, além de portal de notícias | demonstração com dados ilustrativos |
| 🤝 **[Nexus CRM](https://lhnnexus.com/pt/nexus)** | pipeline comercial com automação e arquitetura multiagente | demonstração · liberação no lançamento |
| ✂️ **[CortaLive Pro](https://lhnnexus.com/pt/cortalive)** | gravação de lives, cortes verticais com IA e publicação agendada | **em produção** · [detalhes abaixo](#cortalive) |

<details>
<summary><b>🔒 Engenharia por trás do site</b></summary>

<br/>

| Camada | Escolha |
|---|---|
| **Front-end** | Next.js 15 (App Router), React 19, TypeScript e Tailwind CSS |
| **Experiência** | WebGL (three.js e cobe), GSAP e Framer Motion, respeitando `prefers-reduced-motion` |
| **Idiomas** | nove idiomas no cliente, com português como base |
| **Segurança** | CSP e headers restritivos; modo vitrine *fail-closed*, em que as ferramentas só abrem com liberação explícita no servidor |
| **Back-ends** | FastAPI + SQLite com autenticação própria, fora do deploy público até o lançamento |
| **Entrega** | Vercel, com typecheck, lint, build e testes de regressão de segurança antes de cada publicação |

</details>

---

<a id="cortalive"></a>

## ✂️ CortaLive Pro

<div align="center">

<a href="https://github.com/SrSatriano/CortaLive-Basico">{{pic:cortalive.svg|CortaLive: vídeos e lives viram cortes verticais com legenda e IA}}</a>

<br/><br/>

<a href="https://github.com/SrSatriano/CortaLive-Basico/releases/latest"><img src="https://img.shields.io/badge/Baixar_o_B%C3%A1sico_1.0-gr%C3%A1tis-16a34a?style=for-the-badge&logo=windows&logoColor=white" alt="Baixar o CortaLive Básico 1.0, grátis" /></a>
{{CL_BUY_BADGE}}
<a href="https://github.com/SrSatriano/CortaLive-Basico"><img src="https://img.shields.io/badge/C%C3%B3digo-CortaLive--Basico-181717?style=for-the-badge&logo=github" alt="Código do CortaLive Básico" /></a>
<a href="https://github.com/SrSatriano/CortaLive-Pro/releases/latest"><img src="https://img.shields.io/badge/Instaladores-CortaLive--Pro-db2777?style=for-the-badge&logo=github" alt="Instaladores do CortaLive Pro" /></a>

</div>

{{CL_PROMO}}
**Você escolhe os canais; o CortaLive Pro grava a live, identifica os melhores momentos e publica o corte.** Ele cruza o volume do áudio com o movimento do chat para achar os picos, transcreve no seu PC com Whisper (o áudio não sai da máquina), deixa a IA dar nota de 0 a 10 e escrever título, legenda e hashtags, e corta em vertical com o rosto do streamer em cima, legenda palavra a palavra e crédito ao criador. Depois publica no TikTok, no YouTube Shorts e no Instagram Reels nos horários da sua grade. O **Básico**, grátis e de código aberto, faz a parte do corte com vídeos que você já gravou.

<table>
<tr>
<td width="34%" align="center" valign="top">

<a href="{{CL_SITE}}"><img src="assets/cortalive/video-poster.jpg" alt="Vídeo de 50 segundos com as telas do CortaLive Pro" width="100%" /></a>

<sub>▶ <a href="{{CL_SITE}}">Ver o vídeo de 50 s</a> · telas reais, dados de demonstração</sub>

</td>
<td valign="top">

### 📡 Em produção

O CortaLive nasceu para o meu canal de cortes de games, o **{{CL_SHOWCASE}}**. Desde **{{CL_SINCE}}**, as publicações do canal são feitas pelo próprio Pro, rodando no meu PC. Os resultados podem ser conferidos publicamente:

<a href="{{CL_TIKTOK}}"><img src="https://img.shields.io/badge/TikTok-@afiado.games-000000?style=for-the-badge&logo=tiktok&logoColor=white" alt="TikTok do Afiado Games" /></a>
<a href="{{CL_YOUTUBE}}"><img src="https://img.shields.io/badge/YouTube_Shorts-@AfiadoGames-FF0000?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube do Afiado Games" /></a>
<a href="{{CL_INSTAGRAM}}"><img src="https://img.shields.io/badge/Reels-@afiadogames-E4405F?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram do Afiado Games" /></a>

| Etapa | O que o Pro faz |
|---|---|
| 🎥 **grava** | cola o link do canal (Twitch, YouTube ou Kick) e ele grava em blocos de 5 min, junto com o chat; também procura lives de um jogo |
| 🎯 **escolhe** | áudio + chat acham os picos; abaixo da nota mínima que você definiu, não vira corte |
| ✂️ **corta** | vertical até 4K, com duração e resolução ajustáveis |
| 📤 **posta** | grade de horários por rede; TikTok só recebe cortes acima de 1:10 e Shorts/Reels até 3 min; pausa geral ou por rede |
| 📊 **acompanha** | painel com o que está gravando, fila, próximos posts, métricas e análise |

</td>
</tr>
</table>

<details>
<summary><b>🖼️ Telas reais do CortaLive Pro e comparativo Básico × Pro</b></summary>

<br/>

<table>
<tr>
<td width="50%"><a href="{{CL_SITE}}"><img src="assets/cortalive/visao-geral.webp" alt="CortaLive Pro: visão geral com cortes por dia e próximos posts" width="100%" /></a><br/><sub><b>Visão geral:</b> gravando agora, cortes do dia, fila e próximos posts</sub></td>
<td width="50%"><a href="{{CL_SITE}}"><img src="assets/cortalive/cortes.webp" alt="CortaLive Pro: cortes com a nota da IA" width="100%" /></a><br/><sub><b>Cortes:</b> cada corte com a nota da IA, título e status por rede</sub></td>
</tr>
<tr>
<td width="50%"><a href="{{CL_SITE}}"><img src="assets/cortalive/ao-vivo.webp" alt="CortaLive Pro: lives sendo gravadas" width="100%" /></a><br/><sub><b>Ao vivo:</b> lives sendo gravadas, blocos e mensagens do chat</sub></td>
<td width="50%"><a href="{{CL_SITE}}"><img src="assets/cortalive/agenda.webp" alt="CortaLive Pro: agenda de publicação por rede" width="100%" /></a><br/><sub><b>Agenda:</b> horários por rede e os próximos 7 dias</sub></td>
</tr>
</table>

<sub>Telas do programa com dados de demonstração no lugar dos canais reais.</sub>

<br/>

| | 🟢 [Básico](https://github.com/SrSatriano/CortaLive-Basico) | 🟠 [Pro]({{CL_SITE}}) |
|---|:---:|:---:|
| Corta vídeo ou live que você já gravou | ✅ | ✅ |
| IA escolhe os momentos e escreve título, legenda e hashtags | ✅ | ✅ |
| Legenda palavra a palavra, capa e crédito ao criador | ✅ | ✅ |
| Resolução do corte | 1080x1920 | até 4K (2160x3840) |
| Usa o **chat** para achar os picos | | ✅ |
| **Grava lives sozinho** (Twitch, YouTube, Kick) | | ✅ |
| **Publica** no TikTok, Shorts e Reels | | ✅ |
| Agenda, pausa por rede, métricas e análise | | ✅ |
| Código aberto | ✅ MIT | |
| Licença | livre | vitalícia, até 2 PCs · reembolso em 7 dias |
| Preço | **grátis** | {{CL_PRICE_CELL}} |
| Suporte | Issues | e-mail |

<sub>Windows 10/11 (64 bits) · não precisa de placa de vídeo nem saber editar · IA opcional com a sua chave (Gemini, Vertex, Claude ou OpenAI); sem chave, ele escolhe só pelos picos · <a href="{{CL_INSTALL}}">guia de instalação</a></sub>

</details>

<br/>

<div align="center">

### 🧭 Navegue pelas frentes

{{NAV}}

<br/>

<sub>
<a href="#sobre">👋 Sobre</a> ·
<a href="#protocolos">🛡️ Protocolos</a> ·
<a href="#biblecinema">🎬 BibleCinemaOS</a> ·
<a href="#lhn-nexus">🌐 LHN Nexus</a> ·
<a href="#cortalive">✂️ CortaLive</a> ·
<a href="#em-numeros">📊 Em números</a> ·
<a href="#lhn-sovereign-v90">🛰️ LHN V90</a> ·
<a href="#destaques">⭐ Destaques</a> ·
<a href="#catalogo">🗂️ Catálogo</a> ·
<a href="#ecossistema">🔗 Mapa</a> ·
<a href="#stack">🧰 Stack</a> ·
<a href="#contato">📬 Contato</a>
</sub>

</div>

---

<a id="em-numeros"></a>

## 📊 Em números

<div align="center">

{{pic:overview.svg|Resumo dos repositórios públicos e protocolos AppSec}}

{{pic:categories.svg|Projetos por frente de trabalho}}

<table>
<tr>
<td width="50%">{{pic:languages.svg|Projetos por linguagem principal}}</td>
<td width="50%">{{pic:timeline.svg|Linha do tempo dos repositórios}}</td>
</tr>
</table>

</div>

---

<a id="lhn-sovereign-v90"></a>

## 🛰️ LHN Sovereign V90

<table>
<tr>
<td width="52%" valign="top">

**LHN Sovereign V90** é meu terminal quantitativo local para pesquisa, automação controlada e operação assistida em cripto — desenhado sob o protocolo **P-04 (5 Camadas + Risk Engine Gatekeeper)**.

Ele combina **FastAPI**, **Next.js**, integração com **Bybit V5** (REST + WebSocket com chaves sem permissão de saque), camadas determinísticas de risco, workspace local e módulos de IA em Keras/TensorFlow.

| Camada | Papel |
|---|---|
| 🖥️ **Painel** | leitura de estado, orderflow, parâmetros e operação |
| 🔌 **API & Core** | orquestração, replay, backfill, radar, labeler e ciclo de treino |
| 🛡️ **Risk Engine** | gatekeeper obrigatório: drawdown diário, margem, Fat-Finger e Kill-Switch |
| 🧠 **IA local** | inferência e análise perto dos dados (zero vazamento de contexto) |
| 🗄️ **Workspace** | persistência, reconciliação, auditoria e logs locais |
| 📱 **Mirror** | painel remoto no Android ([lhn-android-apps](https://github.com/SrSatriano/lhn-android-apps)) |

> **Licença:** PolyForm Noncommercial. O código é público para estudo, mas não é MIT.

</td>
<td width="48%" valign="top" align="center">

<a href="https://github.com/SrSatriano/LHN-V90-IA">{{pic:cards/LHN-V90-IA.svg|LHN Sovereign V90}}</a>

<br/><br/>

<a href="https://github.com/SrSatriano/LHN-V90-IA"><img src="https://img.shields.io/badge/Abrir_o_reposit%C3%B3rio-LHN--V90--IA-0891b2?style=for-the-badge&logo=github" alt="Abrir o repositório LHN-V90-IA" /></a>

<img src="https://img.shields.io/badge/FastAPI-9002-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI na porta 9002" />
<img src="https://img.shields.io/badge/Next.js-9090-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js na porta 9090" />
<img src="https://img.shields.io/badge/Bybit-V5-f7a600?style=flat-square" alt="Bybit V5" />
<img src="https://img.shields.io/badge/Risk_Engine-Gatekeeper-e11d48?style=flat-square" alt="Risk Engine Gatekeeper" />

</td>
</tr>
</table>

<div align="center">

{{pic:lhn-architecture.svg|Arquitetura em 5 camadas do LHN Sovereign V90}}

</div>

---

<a id="destaques"></a>

## ⭐ Destaques

Uma seleção dos projetos mais representativos do meu trabalho. Cada card abre o repositório correspondente.

<div align="center">

{{FEATURED}}

</div>

---

<a id="catalogo"></a>

## 🗂️ Catálogo completo

Todos os {{COUNT}} repositórios públicos, agrupados por frente. À esquerda, o card (clique para abrir); à direita, os destaques técnicos, a stack, o status do CI e os links úteis.

> [!NOTE]
> **Selos nos cards:** `NOVO` lançamento recente · `★ DESTAQUE` bom ponto de partida · `CI` testes no GitHub Actions · `ONLINE` tem site publicado · `MIT` / `POLYFORM NC` licença.

{{CATALOG}}

---

<a id="ecossistema"></a>

## 🔗 Mapa dos projetos

Cada frente orbita o LHN: os módulos isolam um problema (latência, risco, inferência, segurança, logs) para estudar e medir separado, e o que amadurece volta para os produtos principais.

<div align="center">

{{pic:constellation.svg|Constelação dos repositórios públicos por frente}}

</div>

---

<a id="por-onde-comecar"></a>

## 🧑‍💻 Por onde começar

| Se você quer ver… | Comece por | Por quê |
|---|---|---|
| 🛡️ **Engenharia & AppSec** | [Protocolos](#protocolos) → [BibleCinemaOS]({{BC_REPO}}) | DPAPI, anti-path-traversal, Zero Trust, TDD e memórias |
| ⚡ **Performance e microestrutura** | [Order Book](https://github.com/SrSatriano/ultra-low-latency-order-book-engine) → [AVX-512 Pricing](https://github.com/SrSatriano/avx512-options-pricing-engine) | C++20 sem dependências, benchmarks e CI |
| 🌐 **Um produto web publicado** | [lhnnexus.com](https://lhnnexus.com/pt) → [Portfólio](https://srsatriano.github.io/portfolio-matheus-satriano/) | Next.js, CSP *fail-closed*, contratos validados e testes |
| 🛰️ **Um sistema completo** | [LHN Sovereign V90](https://github.com/SrSatriano/LHN-V90-IA) → [LHN Android](https://github.com/SrSatriano/lhn-android-apps) | back-end, painel, Risk Engine, IA e app móvel |
| 🧠 **IA local e privacidade** | [Second Mind Vault](https://github.com/SrSatriano/local-rag-second-mind-vault) → [Hallucination Trap](https://github.com/SrSatriano/cognitive-bias-hallucination-trap) | RAG com citações e QA adversarial de LLMs |
| 🇧🇷 **Produto para o Brasil** | [Fiscal OCR](https://github.com/SrSatriano/fiscal-data-ocr-engine) → [Tax-Loss B3](https://github.com/SrSatriano/tax-loss-harvesting-engine) | NF-e, DANFE e imposto de renda na B3 |
| 🎬 **Estúdios & criadores** | [BibleCinemaOS]({{BC_SITE}}) → [CortaLive Pro]({{CL_SITE}}) | produção desktop de cinema bíblico e cortes automáticos 9:16 |
| 🦀 **Rust e sistemas** | [logroute](https://github.com/SrSatriano/high-compression-log-router) → [Terminal TUI](https://github.com/SrSatriano/unified-trading-super-terminal) | Zstd, CLI, Ratatui e testes |
| ⛓️ **Web3** | [Identity Vault ZK](https://github.com/SrSatriano/identity-vault-zk-proofs) → [Honeypot Analyzer](https://github.com/SrSatriano/honeypot-rugpull-analyzer) | provas Groth16 e análise estática de contratos |

<a id="indice"></a>

<details>
<summary><b>📇 Índice A–Z: todos os {{COUNT}} projetos em uma tabela</b></summary>

<br/>

{{INDEX}}

</details>

---

<a id="stack"></a>

## 🧰 Stack & Segurança

<div align="center">

**Linguagens e core**

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=python,rust,cpp,typescript,go,kotlin,java,javascript,solidity,bash&perline=10&theme=light" />
  <img src="https://skillicons.dev/icons?i=python,rust,cpp,typescript,go,kotlin,java,javascript,solidity,bash&perline=10" alt="Python, Rust, C++, TypeScript, Go, Kotlin, Java, JavaScript, Solidity e Bash" />
</picture>

<br/><br/>

**Web, APIs, mobile e dados**

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=fastapi,nextjs,react,vite,tailwind,nodejs,androidstudio,postgres,sqlite,redis&perline=10&theme=light" />
  <img src="https://skillicons.dev/icons?i=fastapi,nextjs,react,vite,tailwind,nodejs,androidstudio,postgres,sqlite,redis&perline=10" alt="FastAPI, Next.js, React, Vite, Tailwind, Node.js, Android, PostgreSQL, SQLite e Redis" />
</picture>

<br/><br/>

**IA e infraestrutura**

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=tensorflow,pytorch,sklearn,docker,ansible,linux,githubactions,nginx,grafana,prometheus&perline=10&theme=light" />
  <img src="https://skillicons.dev/icons?i=tensorflow,pytorch,sklearn,docker,ansible,linux,githubactions,nginx,grafana,prometheus&perline=10" alt="TensorFlow, PyTorch, scikit-learn, Docker, Ansible, Linux, GitHub Actions, Nginx, Grafana e Prometheus" />
</picture>

<br/><br/>

<img src="https://img.shields.io/badge/OWASP_Top_10-Web_%7C_API_%7C_LLM_%7C_MASVS-0f172a?style=flat-square&logo=owasp&logoColor=white" alt="OWASP Top 10" />
<img src="https://img.shields.io/badge/Zero_Trust-CSP_%7C_RLS_%7C_DPAPI-0d9488?style=flat-square" alt="Zero Trust" />
<img src="https://img.shields.io/badge/TDD-Red--Green--Refactor-16a34a?style=flat-square" alt="TDD" />
<img src="https://img.shields.io/badge/MCP-Model_Context_Protocol-7c3aed?style=flat-square" alt="MCP" />
<img src="https://img.shields.io/badge/C%2B%2B20-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C++20" />
<img src="https://img.shields.io/badge/AVX--512-512BD4?style=flat-square&logo=intel&logoColor=white" alt="AVX-512" />
<img src="https://img.shields.io/badge/CUDA-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="CUDA" />
<img src="https://img.shields.io/badge/Jetpack_Compose-4285F4?style=flat-square&logo=jetpackcompose&logoColor=white" alt="Jetpack Compose" />
<img src="https://img.shields.io/badge/PySide6-41CD52?style=flat-square&logo=qt&logoColor=white" alt="PySide6" />
<img src="https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white" alt="Pydantic" />
<img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white" alt="Ollama" />
<img src="https://img.shields.io/badge/vLLM-30A2FF?style=flat-square" alt="vLLM" />
<img src="https://img.shields.io/badge/Whisper-412991?style=flat-square" alt="Whisper" />
<img src="https://img.shields.io/badge/FFmpeg-007808?style=flat-square&logo=ffmpeg&logoColor=white" alt="FFmpeg" />
<img src="https://img.shields.io/badge/eBPF-000000?style=flat-square" alt="eBPF" />
<img src="https://img.shields.io/badge/Zstd-5A5A5A?style=flat-square" alt="Zstd" />
<img src="https://img.shields.io/badge/Bybit_V5-F7A600?style=flat-square" alt="Bybit V5" />
<img src="https://img.shields.io/badge/Luau_--!strict-00A2FF?style=flat-square&logo=roblox&logoColor=white" alt="Luau strict" />
<img src="https://img.shields.io/badge/Circom-ZK-6d28d9?style=flat-square" alt="Circom ZK" />

</div>

---

<a id="atividade"></a>

## 📈 Atividade

<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=SrSatriano&theme=default" />
  <img height="180" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=SrSatriano&theme=github_dark" alt="Estatísticas detalhadas do perfil GitHub" />
</picture>
<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=SrSatriano&theme=default" />
  <img height="180" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=SrSatriano&theme=github_dark" alt="Linguagens por repositório" />
</picture>
<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com/?user=SrSatriano&theme=default&hide_border=true" />
  <img height="180" src="https://streak-stats.demolab.com/?user=SrSatriano&theme=tokyonight&hide_border=true&background=070b14&ring=10b981&fire=22d3ee&currStreakLabel=22d3ee" alt="Sequência de contribuições no GitHub" />
</picture>

</div>

---

<a id="contato"></a>

## 📬 Contato

<div align="center">

<table>
  <tr><td align="center">🛰️</td><td><strong>LHN Nexus</strong></td><td><a href="https://lhnnexus.com/pt">lhnnexus.com</a></td></tr>
  <tr><td align="center">🎬</td><td><strong>BibleCinemaOS</strong></td><td><a href="{{BC_SITE}}">srsatriano.github.io/BibleCinemaOS-Studio</a></td></tr>
  <tr><td align="center">🌐</td><td><strong>Portfólio</strong></td><td><a href="https://srsatriano.github.io/portfolio-matheus-satriano/">srsatriano.github.io/portfolio-matheus-satriano</a></td></tr>
  <tr><td align="center">🐙</td><td><strong>GitHub</strong></td><td><a href="https://github.com/SrSatriano">github.com/SrSatriano</a></td></tr>
  <tr><td align="center">💼</td><td><strong>LinkedIn</strong></td><td><a href="https://www.linkedin.com/in/matheus-rodrigues-satriano">linkedin.com/in/matheus-rodrigues-satriano</a></td></tr>
  <tr><td align="center">🧑‍💻</td><td><strong>g.dev</strong></td><td><a href="https://g.dev/satriano">g.dev/satriano</a></td></tr>
  <tr><td align="center">✉️</td><td><strong>E-mail</strong></td><td><a href="mailto:matheussatriano@hotmail.com">matheussatriano@hotmail.com</a></td></tr>
</table>

<br/>

<a href="https://www.buymeacoffee.com/matheussatriano"><img src="https://img.shields.io/badge/Buy_Me_a_Coffee-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=black" alt="Buy me a coffee" /></a>

<br/><br/>

**Disponível para oportunidades e parcerias em back-end, sistemas quantitativos, IA aplicada, segurança de aplicações e produtos web/desktop.**

<sub>Atualizado em {{UPDATED}} · visuais gerados por <a href="scripts/build_profile.py"><code>scripts/build_profile.py</code></a> com contratos validados e suíte <code>pytest</code> · <a href="SECURITY.md">SECURITY.md</a> · <a href="memorias/03_arquitetura_e_historia.md">memorias/</a></sub>

<br/><br/>

<a href="#topo">⬆ voltar ao topo</a>

<br/><br/>

{{pic:footer.svg|}}

</div>
