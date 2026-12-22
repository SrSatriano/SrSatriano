<a id="topo"></a>

<div align="center">

{{pic:banner.svg|Matheus Rodrigues Satriano: Engenharia de Sistemas, Baixa Latência, IA Local e Cibersegurança}}

<br/>

<samp>
  <a href="https://srsatriano.github.io/portfolio-matheus-satriano/">portfolio</a> ·
  <a href="#panorama">overview</a> ·
  <a href="#escopos-privados">private-scopes</a> ·
  <a href="#protocolos">appsec-protocols</a> ·
  <a href="#modulos">open-source</a> ·
  <a href="#arquitetura">architecture</a> ·
  <a href="#atividade">activity</a>
</samp>

<br/><br/>

<a href="https://srsatriano.github.io/portfolio-matheus-satriano/"><img src="https://img.shields.io/badge/Portf%C3%B3lio_Interativo-Precision_Lab-10b981?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfólio técnico interativo" /></a>
<a href="https://github.com/SrSatriano?tab=repositories"><img src="https://img.shields.io/badge/Reposit%C3%B3rios-Open_Source-181717?style=for-the-badge&logo=github" alt="Repositórios no GitHub" /></a>
<a href="https://www.linkedin.com/in/matheus-rodrigues-satriano"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
<a href="mailto:matheussatriano@hotmail.com"><img src="https://img.shields.io/badge/E--mail-Contato_T%C3%A9cnico-0f172a?style=for-the-badge&logo=minutemailer&logoColor=white" alt="E-mail técnico" /></a>

<br/><br/>

{{STATS}}

<br/><br/>

<sub><code>.cpp</code> · <code>.rs</code> · <code>.py</code> · <code>.ts</code> · <code>.kt</code> · <code>.luau</code> · <code>.bpf.c</code> · <code>.sql</code></sub>

</div>

<br/>

<a id="panorama"></a>

## Engenharia & Foco Técnico

Sou **Matheus Rodrigues Satriano**, graduando em **Ciência da Computação** e engenheiro de software focado em **sistemas de baixa latência, back-end, IA local e cibersegurança por design**.

Trabalho com uma disciplina direta: **contratos formais antes de código, TDD com casos de abuso, isolamento estrito de falhas e execução local-first** sempre que o dado não precisa deixar a máquina.

{{BENTO_OVERVIEW}}

| Frente | Como vira arquitetura | Stack core |
|---|---|---|
| ⚡ **Baixa latência & Quant** | Order book preço-tempo, kernels vetoriais AVX-512, terminais de risco e simulações sem look-ahead bias | `C++20` `Rust` `SIMD` `Python` |
| 🛡️ **Cibersegurança & Governança** | Zero Trust, allowlist de protocolos, CSP, RLS multi-tenant, partidas dobradas ACID, DPAPI e testes hostis | `OWASP` `TDD` `CI` `SAST` |
| 🧠 **IA local & Guardrails** | RAG híbrido (BM25 + RRF) 100% offline, gateways OpenAI-compatíveis e validação determinística antes de executar ações | `Python` `SQLite FTS5` `Ollama` `vLLM` |
| 🛠️ **Sistemas, Kernel & Infra** | Roteadores de log com compressão Zstd, telemetria de latência via eBPF no kernel e isolamento de agentes em micro-VMs | `Rust` `eBPF (C)` `QEMU/KVM` `Zstd` |

---

<a id="escopos-privados"></a>

## 🔒 Arquiteturas de Sistemas Privados (Escopo Público)

Os **{{CASE_COUNT}} sistemas pessoais e proprietários completos permanecem em repositórios privados**. Abaixo está apenas o **escopo arquitetural e o hardening técnico** aplicado em cada projeto — com diagramas interativos completos no [Portfólio Precision Lab](https://srsatriano.github.io/portfolio-matheus-satriano/#estudos).

{{PRIVATE_SCOPES_TABLE}}

---

<a id="protocolos"></a>

## 🛡️ Fundamentos de Engenharia, Cibersegurança & Governança

Cada sistema é projetado sob **{{PROTO_COUNT}} protocolos de domínio** orientados a **Anti-Vibe Coding**, **Código Descartável sobre Contratos Imutáveis**, **TDD com Simulação de Abuso** e **Memórias Persistentes (`memorias/`)**.

<div align="center">

{{pic:protocols.svg|Fundamentos de Engenharia, Cibersegurança e Governança em 7 domínios e pipeline de 5 fases}}

</div>

<br/>

{{PROTOCOLS_TABLE}}

<details>
<summary><b>⚙️ Pipeline Governado de 5 Fases &amp; Memórias Persistentes</b></summary>

<br/>

| Fase | Disciplina | Critério de saída |
|:---:|---|---|
| **01** | **Contratos & Esqueleto** | Topologia de arquivos, interfaces, DTOs, schemas de validação e fronteiras de segurança definidos antes da lógica |
| **02** | **Blindagem & TDD (Red)** | Suíte unitária, concorrência e vetores de abuso (XSS, cross-tenant, double-spend, `NaN`, path traversal) falhando contra os contratos |
| **03** | **Implementação Defensiva (Green)** | Código explícito com *guard clauses*, *early returns*, menor privilégio e zero erro silenciado |
| **04** | **Clean Code & Hardening** | Refatoração SOLID/KISS, otimização de hot path, typecheck/linters e auditoria de segredos/logs |
| **05** | **Memórias Persistentes (`memorias/`)** | Atualização contínua de `01_historico_atualizacoes.md`, `02_backlog_melhorias.md` e `03_arquitetura_e_historia.md` |

</details>

---

<a id="arquitetura"></a>

## 🧭 Arquitetura de Referência (5 Camadas)

<div align="center">

{{pic:architecture.svg|Arquitetura de referência em 5 camadas com Risk Gatekeeper determinístico}}

</div>

---

<a id="modulos"></a>

## ⭐ Módulos Open-Source em Destaque (MIT)

Seleção curada dos **{{COUNT}} repositórios técnicos** com código executável, benchmarks, documentação em português e **{{CI_COUNT}} pipelines de CI ativos**.

<div align="center">

{{FLAGSHIP_CARDS}}

</div>

<details open>
<summary><b>📋 Matriz técnica dos {{COUNT}} módulos curados</b></summary>

<br/>

{{MODULES_TABLE}}

</details>

---

<a id="stack"></a>

## 🧰 Stack Técnica

<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=cpp,rust,python,typescript,go,kotlin,fastapi,nextjs,postgres,sqlite&perline=10&theme=light" />
  <img src="https://skillicons.dev/icons?i=cpp,rust,python,typescript,go,kotlin,fastapi,nextjs,postgres,sqlite&perline=10" alt="C++, Rust, Python, TypeScript, Go, Kotlin, FastAPI, Next.js, PostgreSQL e SQLite" />
</picture>

<br/><br/>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=docker,linux,ansible,githubactions,redis,nginx,prometheus,grafana,tensorflow,pytorch&perline=10&theme=light" />
  <img src="https://skillicons.dev/icons?i=docker,linux,ansible,githubactions,redis,nginx,prometheus,grafana,tensorflow,pytorch&perline=10" alt="Docker, Linux, Ansible, GitHub Actions, Redis, Nginx, Prometheus, Grafana, TensorFlow e PyTorch" />
</picture>

</div>

---

<a id="atividade"></a>

## 📈 Atividade & Contato

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SrSatriano/SrSatriano/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/SrSatriano/SrSatriano/output/github-contribution-grid-snake.svg" />
  <img alt="Gráfico de contribuições animado (snake)" src="https://raw.githubusercontent.com/SrSatriano/SrSatriano/output/github-contribution-grid-snake-dark.svg" />
</picture>

<br/><br/>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=SrSatriano&theme=default" />
  <img height="175" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=SrSatriano&theme=github_dark" alt="Estatísticas do perfil GitHub" />
</picture>
<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=SrSatriano&theme=default" />
  <img height="175" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=SrSatriano&theme=github_dark" alt="Linguagens por repositório" />
</picture>

<br/><br/>

**Portfólio interativo:** [srsatriano.github.io/portfolio-matheus-satriano](https://srsatriano.github.io/portfolio-matheus-satriano/) ·
**LinkedIn:** [matheus-rodrigues-satriano](https://www.linkedin.com/in/matheus-rodrigues-satriano) ·
**g.dev:** [g.dev/satriano](https://g.dev/satriano) ·
**E-mail:** [matheussatriano@hotmail.com](mailto:matheussatriano@hotmail.com)

<sub>Atualizado em {{UPDATED}} · artefatos determinísticos validados por <code>pytest</code> e CI · <a href="SECURITY.md">SECURITY.md</a> · <a href="memorias/03_arquitetura_e_historia.md">memorias/</a></sub>

<br/><br/>

{{pic:footer.svg|}}

</div>
