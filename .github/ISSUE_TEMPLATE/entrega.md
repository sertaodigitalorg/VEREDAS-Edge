---
name: Entrega do VEREDAS-Edge
about: Planejar uma alteração de software ou documentação com DoD e gate local
title: "[Edge] "
labels: ""
assignees: ""
---

## Contexto e comportamento

## Critérios de aceite

## Branch de trabalho sugerida

`<tipo>/issue-<numero>-<descricao>` a partir de `community`.

## Definition of Done e gate local (#83)

Política de origem: [sertaodigitalorg/VEREDAS#83](https://github.com/sertaodigitalorg/VEREDAS/issues/83).
Documento canônico: `sertaodigitalorg/VEREDAS:docs/definition-of-done-gate-local.md`.

- [ ] Branch e PR para `community` identificam número e título desta issue.
- [ ] Para software, testes unitários e funcionais locais e verificações por impacto estão PASS.
- [ ] Para documentação pura, o N/A dos testes de software está justificado e links/exemplos foram validados.
- [ ] Cenários positivos e negativos, SHA, ambiente, comandos, resultados e evidências sanitizadas estão registrados.
- [ ] Falha, skip ou teste não executado não foi tratado como aprovação.
- [ ] Documentação técnica/funcional, manuais, ADRs, notas de versão e conhecimento foram atualizados, ou têm N/A por classe, com links e versões.
- [ ] Acervo Institucional, GPT_SOURCE e Source Pack estão confirmados ou marcados como `PENDING_SYNC`.
- [ ] Checks e revisões obrigatórios foram conferidos; merge/deploy não estão autorizados por este gate.
- [ ] Se aplicável, a homologação reutiliza a issue de publicação conforme #45; smoke HTTPS ocorre após a publicação.

## Evidências, limitações e impacto cruzado
