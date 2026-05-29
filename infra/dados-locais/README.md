# Dados Locais

Configuracoes de armazenamento local embarcado com SQLite como banco inicial.

## Estrutura inicial

- arquivo principal: `apps/local-api/data/edge-local.sqlite`;
- modo recomendado: `WAL` para melhor convivencia entre leitura local e escrita da fila offline;
- `sync_outbox`: fila local de eventos aguardando sincronizacao;
- `edge_telemetry`: eventos de suporte, observabilidade embarcada e trilha operacional.