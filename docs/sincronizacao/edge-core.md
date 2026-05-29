# Sincronizacao Edge-Core

## Objetivo

Permitir que cada no embarcado publique fatos operacionais ao Core assim que houver conectividade disponivel.

## Fluxo base

1. O Edge registra eventos localmente.
2. O dispositivo organiza lotes por prioridade e tempo.
3. O Core recebe e confirma o processamento.
4. O Edge marca os eventos como reconciliados.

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

## Contrato compartilhado

O schema base desta primeira iteracao fica em `contracts/sync-event.schema.json`.
