# AGENTS.md — VEREDAS-Edge

## Bootstrap SDKA

1. Leia README e instruções locais aplicáveis; consulte https://github.com/sertaodigitalorg/SD-Knowledge (AGENTS.md, skills/sertaodigital-core/SKILL.md, workflow de roteamento, knowledge.yaml, products.yaml, repositories.yaml e docs/SOURCE_OF_TRUTH.md).
2. Resolva a Skill veredas pelo índice. Enquanto inactive ou ausente, use contexto institucional e registre lacuna; não trate a Skill como autoridade ativa. Após ativação revisada, carregue skills/veredas/SKILL.md.
3. Drive é MASTER funcional; GitHub é MASTER técnico; GPT_SOURCE é derivado. Falha de acesso não prova inexistência. Aplique READ/WRITE/ACCESS.
4. Consulte https://github.com/sertaodigitalorg/VEREDAS/issues/2 e docs/TECHNICAL_DECISION_GOVERNANCE.md na SDKA antes de decisões técnicas.

## Escopo local

Edge: Node.js, SQLite WAL, outbox e MQTT conforme código. Preserve contratos Core, idempotência, retries e tratamento de conflitos; não presuma autorização offline. Leia README e Makefile; teste sincronização em ambiente controlado.

## Fluxo de trabalho

- Baseline funcional: MVP municipal independente, Saúde e Educação, órgãos e instalações compartilhadas, frota, motoristas, escalas, identificação QR/NFC/RFID e sessões com evidências. Consulte o MASTER autorizado; não confunda requisitos com implementação.
- Inspecione código e testes atuais; trabalhe em branch e abra PR. Não faça merge, deploy ou migração destrutiva sem autorização. Use Makefile e comandos documentados; relate testes realmente executados e lacunas.
- Não exponha credenciais, fotos, GPS ou dados pessoais reais; use fixtures sintéticas. Identificadores físicos não são autenticação.
- Execute Cross-Layer Impact Check; sincronize fontes autorizadas ou registre Prompt Handoff/PENDING_SYNC. Preserve contratos e documente mudanças.

## DoD e gate local — VEREDAS#83

Aplicar a [política institucional](https://github.com/sertaodigitalorg/VEREDAS/blob/chore/issue-83-governanca-dod-gate-local/docs/definition-of-done-gate-local.md) às entregas em desenvolvimento: branch de trabalho baseada em community, PR rastreando issue central, testes unitários e funcionais locais de software, complementares por impacto, SHA/ambiente/comandos/resultados e evidências sanitizadas. Falha, skip ou teste não executado não é PASS. Para documentação pura, justificar N/A e verificar links/exemplos. Registrar documentação técnica/funcional, manuais, ADRs, release notes e fontes de conhecimento com links/versões e PENDING_SYNC quando a sincronização não for confirmada. Nenhum merge, deploy ou alteração de SDKA automática; preservar #45, checks e revisões.
