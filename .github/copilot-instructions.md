# Copilot — bootstrap

Read and apply [AGENTS.md](../AGENTS.md) before work. Follow its SDKA routing, local scope and review requirements.

## Fluxo comunitário

- Crie mudanças em uma branch de trabalho e abra o PR para `community`.
- Promova somente `community` para `integration` e `integration` para `main`.
- Não envie mudanças de trabalho diretamente para `integration` ou `main`.
- Trate `community`, `integration` e `main` como branches permanentes e protegidas.

## Rastreabilidade

As issues de trabalho e de publicação do Edge ficam centralizadas no repositório
[`sertaodigitalorg/VEREDAS`](https://github.com/sertaodigitalorg/VEREDAS/issues),
conforme a governança do workspace.

- PR para `community`: inclua uma linha `Issues: sertaodigitalorg/VEREDAS#12`.
  Mais de uma issue pode ser informada, separada por vírgula.
- PR para `integration` ou `main`: inclua uma linha
  `Publicação: sertaodigitalorg/VEREDAS#56`. A issue deve ter título iniciado por
  `Publicação:` e deve ser reutilizada nas duas promoções da candidata.
- Registre na descrição os testes realmente executados e as limitações conhecidas.

O contrato de manifesto em avaliação no TDG-02 está descrito no
[ADR da candidata versionada](../docs/arquitetura/adr-governanca-candidata-versionada.md).
Durante a avaliação, mantenha as referências legadas exigidas pelo check ativo.

Consulte [Governança de contribuições](../docs/governanca-contribuicoes.md).

## DoD e gate local (#83)

Política de origem: [sertaodigitalorg/VEREDAS#83](https://github.com/sertaodigitalorg/VEREDAS/issues/83).
Documento canônico: `sertaodigitalorg/VEREDAS:docs/definition-of-done-gate-local.md`.

Para issues novas ou em desenvolvimento, proponha branch `<tipo>/issue-<numero>-<descricao>` baseada em `community`. O PR para `community` identifica o número e o título real da issue e traz `Issues: sertaodigitalorg/VEREDAS#<numero>` e `Refs sertaodigitalorg/VEREDAS#<numero>`. Para software, execute testes unitários e funcionais locais e as verificações complementares por impacto, incluindo cenários positivos e negativos. Registre SHA exato, ambiente, comandos, resultados e evidências sanitizadas; falha, skip ou não execução não é aprovação.

Em mudança exclusivamente documental, justifique o N/A dos testes de software e valide links e exemplos. Atualize documentação técnica e funcional, manuais, ADRs, notas de versão e conhecimento, com links, versões ou N/A por classe. Registre `PENDING_SYNC` enquanto as fontes oficiais não forem confirmadas. Preserve #45, revisões e CI; o gate local não autoriza merge ou deploy, e smoke HTTPS é pós-publicação.
