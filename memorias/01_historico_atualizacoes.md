# Histórico de Atualizações — Perfil GitHub `@SrSatriano`

## [2026-12-22 - PROFILE-GOV-01] Fundamentos de Engenharia, Cibersegurança, BibleCinemaOS e Visual Sovereign

- **Arquivos Afetados:**
  - `data/projects.json`
  - `scripts/build_profile.py`
  - `templates/README.md`
  - `README.md` e `assets/{dark,light}/**/*.svg` (148 SVGs regenerados)
  - `tests/test_build_profile.py`
  - `.github/workflows/ci.yml`
  - `SECURITY.md`, `.gitignore`, `memorias/*`
- **O que foi feito:**
  - Adicionado o catálogo estruturado dos **7 Protocolos de Engenharia, Cibersegurança & Governança** (`P-01` a `P-07`) e o **Pipeline Governado de 5 Fases** em `data/projects.json`.
  - Incluído o lançamento **BibleCinemaOS Studio Pro v1.11.0** no catálogo (46 repositórios públicos) com banner SVG próprio (`biblecinema.svg`), selos de download/manual/SHA-256 e destaques da auditoria desktop (DPAPI, bloqueio `../`, `nosniff`, WCAG 4.5:1).
  - Elevação visual dos SVGs (dark e light): nova paleta Sovereign Obsidian + Cyan/Emerald/Amber, specular top hairlines, novo blueprint `protocols.svg`, `lhn-architecture.svg` atualizado para as 5 camadas com Risk Engine Gatekeeper, `timeline.svg` com marco de dez/2026 e limpeza automática do cupom expirado de nov/2026.
  - Hardening de `scripts/build_profile.py`: allowlist estrita de protocolos de URL (`https:`, `http:`, `mailto:`), validação completa de contratos (`validate_catalog`), modo `--check` determinístico para CI e escape XML completo.
  - Criada suíte TDD + casos de abuso em `tests/test_build_profile.py` (24 testes passando, incluindo validação XML de todos os 148 SVGs gerados) e pipeline CI em `.github/workflows/ci.yml`.
- **Motivo / Demanda:**
  - Incorporar os fundamentos de engenharia, cibersegurança e governança do catálogo de 7 domínios no perfil GitHub, atualizar os projetos recentes e elevar o padrão visual e de verificação automatizada.
- **Impactos / Breaking Changes:**
  - Nenhum breaking change externo; `README.md` continua 100% compatível com dark/light mode nativo do GitHub.
- **Validação de Segurança:**
  - Allowlist bloqueia `javascript:`, `data:`, `vbscript:`, `file:` e caracteres de controle.
  - Escape XML neutraliza payloads `<script>` e atributos maliciosos em todos os SVGs.
  - Zero segredos versionados; `.gitignore` bloqueia `.env`, chaves e caches.
