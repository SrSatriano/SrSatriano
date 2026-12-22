# Histórico de Atualizações — Perfil GitHub `@SrSatriano`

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
