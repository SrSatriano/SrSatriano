# Histórico de Atualizações — Perfil GitHub `@SrSatriano`

## [2026-12-22 - PROFILE-GOV-03] Padrões Elite GitHub (`antfu`/`simonw`/`Caneco`), Escopos Privados e Contribution Snake CI

- **Arquivos Afetados:**
  - `data/projects.json`, `scripts/build_profile.py`, `templates/README.md`, `README.md`
  - `.github/workflows/snake.yml` (novo workflow GitHub Actions com `Platane/snk/svg-only@v3`)
  - `assets/{dark,light}/banner.svg`, `tests/test_build_profile.py`
- **O que foi feito:**
  - Adicionada seção pública **Arquiteturas de Sistemas Privados (Escopo Público)** documentando os 4 case studies arquiteturais (`CS-01`..`CS-04`, visibilidade `Private Core`), preservando os 6 repositórios pessoais estritamente privados e sem qualquer link ou slug privado exposto.
  - Elevação visual inspirada nos melhores perfis técnicos do GitHub: barra de navegação `<samp>` monospace (`antfu`), linha de extensões core (`.cpp · .rs · .py · .ts · .kt · .luau · .bpf.c · .sql`, `Caneco`), tabela Bento técnica de 3 colunas (`Open-Source MIT` | `Private Architecture Scopes` | `AppSec & Governance`, `simonw`) e gráfico animado **Contribution Snake** dark/light automatizado via Actions (`output` branch).
  - Expandida a suíte `tests/test_build_profile.py` validando `case_studies`, `readings`, presença de `<samp>` e manutenção de zero vazamentos de repos privados ou copy comercial.
- **Validação:**
  - 18/18 testes passando em `pytest` + `build_profile.py --check` (33 artefatos sincronizados).

## [2026-12-22 - PROFILE-GOV-02] Perfil 100% Técnico, Remoção de Vendas e Proteção de Repositórios Privados

- **Arquivos Afetados:**
  - `data/projects.json`, `scripts/build_profile.py`, `templates/README.md`, `README.md`
  - `assets/{dark,light}/*.svg` e `assets/{dark,light}/cards/*.svg` (32 SVGs técnicos)
  - Removido: `assets/cortalive/` e SVGs comerciais antigos
  - `tests/test_build_profile.py`
- **O que foi feito:**
  - Privatizados no GitHub os 6 repositórios pessoais (`vagas-alerta`, `rotanorte`, `loteria-ia`, `omniforge-studio`, `videoos`, `satriano-studio`) e removida qualquer menção a eles do catálogo e README.
  - Removido 100% do conteúdo comercial/vendas do perfil técnico (CortaLive Pro, preços, cupons, Cakto, Buy Me a Coffee, BibleCinemaOS comercial, lhnnexus e canais).
  - Curadoria enxuta dos **12 módulos técnicos open-source (MIT)** de maior substância (C++20, Rust, Python, TypeScript, eBPF) + blueprint dos **7 Protocolos AppSec (`P-01`..`P-07`)** + **Arquitetura de Referência em 5 Camadas**.
  - Adicionados testes automatizados anti-vazamento em `tests/test_build_profile.py` bloqueando qualquer retorno acidental de repositórios privados ou termos comerciais no README.
- **Validação de Segurança & Privacidade:**
  - 18/18 testes passando em `pytest` + `build_profile.py --check` validando 33 artefatos determinísticos.
  - Confirmado via API do GitHub `private=True` nos 6 repositórios pessoais.

## [2026-12-22 - PROFILE-GOV-01] Introdução dos 7 Protocolos, CI e Memórias Persistentes
- Primeira versão do gerador validado com allowlist de URLs, CI no GitHub Actions, `SECURITY.md` e governança em `memorias/`.
