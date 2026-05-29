# Local API

Servico local do Edge para operacao embarcada, acesso offline e sincronizacao com o Core.

## Endpoints iniciais

- `GET /health`
- `GET /api/v1/context`
- `POST /api/v1/sync`
- `GET /api/v1/sync/template`

## Objetivo inicial

Fornecer uma camada local simples para os PWAs consumirem estado, contexto do veiculo e fila de sincronizacao.

## Contrato de sincronizacao

Envelope minimo aceito nesta iteracao:

- `eventId`
- `event`
- `edgeId`
- `occurredAt`
- `payload`