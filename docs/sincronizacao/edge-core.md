# Sincronizacao Edge-Core

## Objetivo

Permitir que cada no embarcado publique fatos operacionais ao Core assim que houver conectividade disponivel.

## Fluxo base

1. O Edge registra eventos localmente.
2. O dispositivo organiza lotes por prioridade e tempo.
3. O Core valida o envelope, deduplica por `eventId` e persiste o registro em `sync_event`.
4. O Core responde `202 Accepted` para eventos novos ou `200 duplicate` para reenvios.
5. O Edge marca os eventos como reconciliados.

Nesta iteracao inicial, o Edge persiste a fila local em SQLite na tabela `sync_outbox` e registra trilhas operacionais em `edge_telemetry`.

## Envelope minimo

Campos obrigatorios:

- `eventId`;
- `event`;
- `edgeId`;
- `occurredAt`;
- `payload`.

Campos recomendados:

- `aggregateType`;
- `aggregateId`;
- `traceId`;
- `context`.

## Cuidados

- evitar duplicidade por idempotencia;
- manter ordenacao logica quando houver dependencia de eventos;
- registrar falhas de envio para auditoria e retentativa.
- expor pendencias offline por endpoint local para PWAs e suporte tecnico.

## Contrato compartilhado

O schema base desta primeira iteracao fica em `contracts/sync-event.schema.json`.
