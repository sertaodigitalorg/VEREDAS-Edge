# AGENTS.md — VEREDAS-Edge

## Bootstrap SDKA

1. Leia README e instruções locais aplicáveis; consulte https://github.com/sertaodigitalorg/SD-Knowledge (AGENTS.md, skills/sertaodigital-core/SKILL.md, workflow de roteamento, knowledge.yaml, products.yaml, repositories.yaml e docs/SOURCE_OF_TRUTH.md).
2. Resolva a Skill veredas pelo índice. Enquanto inactive ou ausente, use contexto institucional e registre lacuna; não trate a Skill como autoridade ativa. Após ativação revisada, carregue skills/veredas/SKILL.md.
3. Drive é MASTER funcional; GitHub é MASTER técnico; GPT_SOURCE é derivado. Falha de acesso não prova inexistência. Aplique READ/WRITE/ACCESS.
4. Consulte https://github.com/sertaodigitalorg/VEREDAS/issues/2 e docs/TECHNICAL_DECISION_GOVERNANCE.md na SDKA antes de decisões técnicas.

## Escopo local

Antes de consultar ou atualizar a memória de desenvolvimento, leia [MEMORY.md](MEMORY.md). Mantenha o conteúdo de `.memory/` exclusivamente local.

Edge: Node.js, SQLite WAL, outbox e MQTT conforme código. Preserve contratos Core, idempotência, retries e tratamento de conflitos; não presuma autorização offline. Leia README e Makefile; teste sincronização em ambiente controlado.

## Fluxo de trabalho

- Baseline funcional: MVP municipal independente, Saúde e Educação, órgãos e instalações compartilhadas, frota, motoristas, escalas, identificação QR/NFC/RFID e sessões com evidências. Consulte o MASTER autorizado; não confunda requisitos com implementação.
- Inspecione código e testes atuais; trabalhe em branch e abra PR. Não faça merge, deploy ou migração destrutiva sem autorização. Use Makefile e comandos documentados; relate testes realmente executados e lacunas.
- Não exponha credenciais, fotos, GPS ou dados pessoais reais; use fixtures sintéticas. Identificadores físicos não são autenticação.
- Execute Cross-Layer Impact Check; sincronize fontes autorizadas ou registre Prompt Handoff/PENDING_SYNC. Preserve contratos e documente mudanças.

## DoD e gate local — VEREDAS#83

Política de origem: [sertaodigitalorg/VEREDAS#83](https://github.com/sertaodigitalorg/VEREDAS/issues/83).
Documento canônico: `sertaodigitalorg/VEREDAS:docs/definition-of-done-gate-local.md`.

Aplique-a a issues novas e entregas ainda em desenvolvimento, sem reabrir trabalho concluído. Trabalhe em branch baseada em `community` e encaminhe PR rastreável. Para software, testes unitários e funcionais locais são obrigatórios; regressão, integração, segurança, migração, build, offline e hardware são avaliados conforme impacto, com cenários positivos e negativos. Registre SHA exato, ambiente, comandos, resultados e evidências sanitizadas. Falha, skip ou não execução não é aprovação.

Para entrega exclusivamente documental, documente o N/A dos testes de software e valide links e exemplos. Atualize documentação técnica e funcional, manuais, ADRs, notas de versão e conhecimento conforme impacto, com links, versões ou N/A por classe; use `PENDING_SYNC` enquanto Acervo Institucional, GPT_SOURCE ou Source Pack não estiver confirmado. Preserve #45, checks, revisões e autorização explícita: gate local não autoriza merge nem deploy, e smoke HTTPS pertence à validação pós-publicação.
