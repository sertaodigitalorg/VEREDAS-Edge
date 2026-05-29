# Local API

Servico local do Edge para operacao embarcada, acesso offline e sincronizacao com o Core.

## Endpoints iniciais

- `GET /health`
- `GET /api/v1/context`
- `POST /api/v1/sync`
- `GET /api/v1/sync/template`
- `GET /api/v1/sync/queue`
- `GET /api/v1/sync/stats`
- `GET /api/v1/offline/pending`
- `POST /api/v1/telemetry`
- `GET /api/v1/telemetry/recent`

## Objetivo inicial

Fornecer uma camada local simples para os PWAs consumirem estado, contexto do veiculo, fila de sincronizacao, telemetria local e pendencias offline.

## Armazenamento embarcado

- banco local: SQLite em `apps/local-api/data/edge-local.sqlite`;
- modo de journal: `WAL`;
- tabelas iniciais: `sync_outbox` e `edge_telemetry`;
- objetivo: manter fila offline-first, auditoria local e leitura rapida pelos PWAs.

## Contrato de sincronizacao

Envelope minimo aceito nesta iteracao:

- `eventId`
- `event`
- `edgeId`
- `occurredAt`
- `payload`