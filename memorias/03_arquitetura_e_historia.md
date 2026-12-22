# Arquitetura e História — Perfil GitHub `@SrSatriano`

## 1. Visão Geral
O repositório `SrSatriano/SrSatriano` é um perfil GitHub **100% técnico, enxuto e sem conteúdo comercial**, focado em engenharia de sistemas de baixa latência, IA local e cibersegurança por design. Todos os 32 SVGs (dark/light) e o `README.md` são gerados deterministicamente por `scripts/build_profile.py` usando apenas a biblioteca padrão do Python.

## 2. Arquitetura e Fluxo de Dados
```text
data/projects.json  ──┐
                      ├──► validate_catalog() + validate_url() ──► scripts/build_profile.py
templates/README.md ──┘                                                 │
                                                                        ├──► assets/dark/*.svg (16 SVGs)
                                                                        ├──► assets/light/*.svg (16 SVGs)
                                                                        └──► README.md
```

- **Fonte única de verdade:** `data/projects.json` mantém exatamente os **12 módulos open-source MIT**, os **7 protocolos de engenharia/cibersegurança (`P-01`..`P-07`)** com snippets de contratos e vetores de abuso, e o **Pipeline Governado de 5 Fases**. O mesmo JSON alimenta o portfólio `portfolio-matheus-satriano/data/catalog.json`.

## 3. Postura de Segurança, Privacidade & Anti-Regressão
- **Allowlist de URLs (`validate_url`):** aceita apenas `https:`, `http:` e `mailto:`.
- **Escape XML/SVG:** protege todos os textos interpolados nos SVGs contra injeção de tags/atributos.
- **Guardas de Privacidade e Foco Técnico:** `tests/test_build_profile.py` falha o CI caso algum repositório pessoal privatizado ou termo de venda apareça no catálogo ou no `README.md`.

## 4. História da Implementação
- **Mai 2026:** Perfil inicial com badges e lista de módulos.
- **Nov 2026:** Migração para gerador SVG dark/light em Python.
- **Dez 2026:** Limpeza total de conteúdo comercial, privatização de 6 projetos pessoais no GitHub, adoção da paleta **Obsidian & Tungsten Precision**, curadoria de 12 módulos MIT + 7 protocolos AppSec, suíte TDD/abuso e CI de verificação.
