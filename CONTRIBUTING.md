# Contribuindo com o VEREDAS-Edge

Leia primeiro [AGENTS.md](AGENTS.md) e [Governança de contribuições](docs/governanca-contribuicoes.md). Trabalhe a partir de `community`, use uma branch `<tipo>/issue-<numero>-<descricao>` e abra PR rastreando a issue central; não faça merge, deploy ou migração destrutiva sem autorização.

## Definition of Done e gate local (#83)

Política de origem: [sertaodigitalorg/VEREDAS#83](https://github.com/sertaodigitalorg/VEREDAS/issues/83).
Documento canônico: `sertaodigitalorg/VEREDAS:docs/definition-of-done-gate-local.md`.

Para software, execute testes unitários e funcionais locais e validações complementares por impacto, inclusive cenários positivos e negativos. Registre SHA exato, ambiente, comandos, resultados e evidências sanitizadas. Falha, skip ou teste não executado não é aprovação.

Para alteração exclusivamente documental, justifique o N/A dos testes de software e valide links e exemplos com `make validate-docs`. Atualize documentação técnica e funcional, manuais, ADRs, notas de versão e conhecimento conforme impacto, com links, versões ou N/A por classe. Registre `PENDING_SYNC` quando Acervo Institucional, GPT_SOURCE ou Source Pack não puder ser confirmado.

Preserve #45, os checks e as revisões. O gate local não autoriza merge ou deploy; smoke HTTPS pertence à validação pós-publicação. Use o template de PR e o [template de issue](.github/ISSUE_TEMPLATE/entrega.md) para tornar critérios e evidências verificáveis.
