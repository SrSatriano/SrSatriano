# Política de Segurança — SrSatriano

Este repositório segue princípios de **Segurança por Design (Zero Trust)** e **Engenharia Defensiva**:

- **Zero segredos versionados:** nenhuma chave de API, token ou credencial reside no código ou nos arquivos de dados.
- **Allowlist de URLs:** todos os links gerados em `README.md` e nos SVGs passam por validação estrita de protocolo (`https:`, `http:`, `mailto:`), bloqueando vetores `javascript:` e `data:`.
- **Sanitização XML/SVG:** todo texto interpolado em gráficos SVG é escapado via `xml.sax.saxutils.escape`, prevenindo injeção de tags `<script>` ou atributos maliciosos.
- **CI automatizado:** toda alteração passa pela suíte de testes unitários e de abuso (`pytest`) e por verificação de sincronia determinística dos artefatos gerados.

## Reportando vulnerabilidades

Caso identifique qualquer problema de segurança neste perfil ou em algum repositório público de `@SrSatriano`, reporte de forma privada por e-mail:

- **Contato:** `matheussatriano@hotmail.com`
- **Escopo:** vazamento acidental de dados, links maliciosos, XSS/injeção em artefatos ou problemas de pipeline CI.
