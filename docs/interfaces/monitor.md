# Interface do Monitor

## Responsabilidade

Oferecer supervisao operacional em tempo real sobre presenca, alertas e ocorrencias.

## Origem oficial do frontend

O frontend oficial do monitor e o app `pwa-monitor` no repositorio `VEREDAS-PWA`.
Este repositorio Edge nao mantem mais uma copia local da interface.

## Capacidades iniciais

- confirmacao manual de passageiro;
- visualizacao de pendencias;
- tratativa de alertas de seguranca;
- registro rapido de ocorrencias.

## Papel do Edge

O Edge deve fornecer ao `pwa-monitor`:

- listas locais de passageiros e presencas;
- contexto embarcado e estado da viagem;
- operacao resiliente sem conectividade;
- sincronizacao posterior de ocorrencias e tratativas.
