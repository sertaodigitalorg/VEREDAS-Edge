# PWA Monitor legado

Este diretório permanece apenas como apontamento de migração.

O PWA oficial do monitor foi movido para o repositório `VEREDAS-PWA`:

- https://github.com/sertaodigitalorg/VEREDAS-PWA.git

Para executar ou evoluir o frontend, use a aplicação Angular `pwa-monitor` no stack `VEREDAS-PWA`.
O `VEREDAS-Edge` mantém apenas a API local e o contexto offline consumidos por esse PWA.# PWA Monitor

Implementacao legada local da interface embarcada do monitor.

## Estado atual

- a manutencao ativa foi movida para `https://github.com/sertaodigitalorg/VEREDAS-PWA.git`;
- o frontend oficial do monitor agora e o app `pwa-monitor` no repositorio `VEREDAS-PWA`;
- o Edge deve fornecer contexto local e sincronizacao, mas nao manter este frontend como origem principal.

## Objetivo inicial

Oferecer uma PWA instalavel para presenca, alertas e tratamento rapido de inconsistencias operacionais.