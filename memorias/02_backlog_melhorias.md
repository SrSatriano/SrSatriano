# Backlog de Melhorias — Perfil GitHub `@SrSatriano`

## [PROF-01] Workflow agendado para auditoria automática de drift com a API do GitHub
- **Contexto / Gargalo:** Novos repositórios públicos ou novas releases exigem atualização manual em `data/projects.json`.
- **Abordagem Sugerida:** Criar um script CLI opcional (`scripts/sync_github_check.py`) que compara `data/projects.json` com `gh repo list` e alerta repositórios ausentes ou datas divergentes sem sobrescrever descrições curadas.
- **Classificação de Risco / Impacto:** Baixo risco · Alto valor de manutenção.

## [PROF-02] Verificação automática de links quebrados no CI
- **Contexto / Gargalo:** URLs externas (demos, releases, badges) podem mudar ao longo do tempo.
- **Abordagem Sugerida:** Adicionar job semanal com timeout curto para checar HTTP 200/301 em links externos sem bloquear pushes rápidos.
- **Classificação de Risco / Impacto:** Baixo risco · Médio impacto em confiabilidade.

## [PROF-03] Otimização de contraste WCAG em todas as variações claras dos SVGs
- **Contexto / Gargalo:** Alguns tons pastéis de categorias em modo claro podem perder contraste em monitores de baixo brilho.
- **Abordagem Sugerida:** Adicionar teste automatizado em `tests/test_build_profile.py` calculando razão de contraste luminância relativa (>= 4.5:1) para pares texto/fundo nos temas dark e light.
- **Classificação de Risco / Impacto:** Baixo risco · Alto impacto visual e de acessibilidade.
