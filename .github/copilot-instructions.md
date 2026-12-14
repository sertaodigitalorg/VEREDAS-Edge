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

Consulte [Governança de contribuições](../docs/governanca-contribuicoes.md).

## DoD e gate local (#83)

Política institucional: https://github.com/sertaodigitalorg/VEREDAS/blob/chore/issue-83-governanca-dod-gate-local/docs/definition-of-done-gate-local.md. Toda issue nova/em desenvolvimento propõe branch `<tipo>/issue-<numero>-<descricao>`; PR de trabalho para community identifica número e título da issue no título e `Issues: sertaodigitalorg/VEREDAS#<numero>` e `Refs sertaodigitalorg/VEREDAS#<numero>` no corpo. Testes unitários e funcionais locais para software, cenários positivos/negativos e verificações por impacto; registrar SHA, comandos, ambiente, resultados e evidências sanitizadas. Falha/skip/não executado não é aprovação. Em documentação pura, justificar N/A e validar links e exemplos. Sincronizar documentação e fontes oficiais conforme acesso; registrar PENDING_SYNC quando não verificado. Respeitar #45, revisões e CI; não exigir smoke HTTPS antes da publicação autorizada.
