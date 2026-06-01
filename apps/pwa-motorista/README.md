# PWA Motorista legado

Este diretório permanece apenas como apontamento de migração.

O PWA oficial do motorista foi movido para o repositório `VEREDAS-PWA`:

- https://github.com/sertaodigitalorg/VEREDAS-PWA.git

Para executar ou evoluir o frontend, use a aplicação Angular `pwa-motorista` no stack `VEREDAS-PWA`.
O `VEREDAS-Edge` mantém apenas a API local e o contexto offline consumidos por esse PWA.# PWA Motorista

Implementacao legada local da interface embarcada do motorista.

## Estado atual

- a manutencao ativa foi movida para `https://github.com/sertaodigitalorg/VEREDAS-PWA.git`;
- o frontend oficial do motorista agora e o app `pwa-motorista` no repositorio `VEREDAS-PWA`;
- o Edge deve fornecer contexto local e sincronizacao, mas nao manter este frontend como origem principal.

## Objetivo inicial

Oferecer uma PWA instalavel com painel operacional enxuto para rota, status da viagem e alertas criticos.