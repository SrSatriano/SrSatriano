# Arquitetura e História — Perfil GitHub `@SrSatriano`

## 1. Visão Geral
O repositório `SrSatriano/SrSatriano` atua como vitrine técnica e dossiê de engenharia do perfil GitHub de **Matheus Rodrigues Satriano**, gerado de forma 100% determinística por `scripts/build_profile.py` usando exclusivamente a biblioteca padrão do Python.

## 2. Arquitetura e Fluxo de Dados
```text
data/projects.json  ──┐
                      ├──► validate_catalog() + validate_url() ──► scripts/build_profile.py
templates/README.md ──┘                                                 │
                                                                        ├──► assets/dark/**/*.svg (74 SVGs)
                                                                        ├──► assets/light/**/*.svg (74 SVGs)
                                                                        └──► README.md
```

- **Fonte única de verdade:** `data/projects.json` contém os 46 repositórios públicos, as 7 frentes, os 7 protocolos de engenharia/cibersegurança (`P-01` a `P-07`), o pipeline governado de 5 fases e os blocos de produtos (`cortalive`, `biblecinema`). O mesmo arquivo alimenta o portfólio web em `portfolio-matheus-satriano/data/catalog.json`.
- **Tema adaptativo:** todas as ilustrações usam `<picture>` com `prefers-color-scheme: dark/light`, entregando artes geradas sob medida para cada tema do GitHub.

## 3. Postura de Segurança & Qualidade
- **Allowlist de URLs:** `validate_url()` permite exclusivamente `https:`, `http:` e `mailto:` e rejeita caracteres de controle ou tags HTML.
- **Escape XML/SVG:** todas as strings interpoladas passam por `xml.sax.saxutils.escape(..., {'"': "&quot;", "'": "&#39;"})`.
- **Verificação no CI:** `.github/workflows/ci.yml` executa `pytest -v tests/` (incluindo parse XML de todos os 148 SVGs e testes de abuso XSS) seguido de `python scripts/build_profile.py --check`.

## 4. História da Implementação
- **Mai 2026:** Primeira versão estática do perfil com badges e tabela de 30 módulos.
- **Nov 2026:** Adoção do gerador `scripts/build_profile.py` com temas dark/light, catálogo de 45 projetos, destaque do CortaLive Pro e ecossistema LHN Nexus.
- **Dez 2026:** Incorporação do **BibleCinemaOS Studio Pro v1.11.0** (46 repositórios), blueprint visual dos **7 Protocolos de Engenharia & Cibersegurança**, atualização arquitetural do LHN V90 em 5 camadas, suíte TDD/abuso em `pytest`, CI de validação e governança em `memorias/`.
