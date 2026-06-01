# Arquitetura do Edge Embarcado

## Visao geral

O VEREDAS Edge representa o no inteligente embarcado em cada veiculo da operacao. Ele precisa manter a operacao local ativa mesmo sem conectividade, executar processamento de borda, integrar sensores fisicos e sincronizar posteriormente com o Core.

## Papel do Edge na arquitetura geral

O Edge materializa a camada embarcada da plataforma e e responsavel por:

- operacao offline-first dentro do veiculo;
- exposicao de rede Wi-Fi local;
- processamento local de sensores e cameras;
- exposicao de contexto local para os PWAs operacionais hospedados em `VEREDAS-PWA`;
- armazenamento temporario local;
- sincronizacao posterior com o Core;
- preparacao para IA embarcada.

## Componentes previstos

### Aplicacoes

- API Local em `apps/local-api`;
- PWAs oficiais no repositorio `https://github.com/sertaodigitalorg/VEREDAS-PWA.git`;
- Edge Admin em `apps/edge-admin`.

Os apps `pwa-motorista` e `pwa-monitor` nao possuem mais diretorios locais neste repositorio. O Edge publica contexto, sincronizacao e operacao offline para os PWAs mantidos em `VEREDAS-PWA`.

### Capacidades embarcadas

- GPS;
- telemetria;
- sensores;
- cameras;
- IA embarcada;
- sincronizacao offline.

### Infraestrutura local

- Docker;
- banco local, com previsao inicial de SQLite;
- Wi-Fi local para acesso por celulares ou tablets;
- suporte futuro a hardware como Raspberry Pi, Mini PC industrial e NVIDIA Jetson.

## Fluxo operacional embarcado

O dispositivo embarcado deve:

- validar inicio de viagem por motorista e monitor;
- carregar rota e lista esperada de passageiros;
- detectar eventos como parada, abertura de porta e movimentacao;
- apoiar embarque e desembarque;
- capturar evidencias operacionais e telemetria;
- manter funcionamento continuo sem internet;
- sincronizar eventos assim que houver conectividade.

## Reconhecimento inteligente

O Edge e a base para o reconhecimento ambiental continuo dentro do veiculo. Entre as funcoes previstas estao:

- reconhecimento facial embarcado;
- contagem de passageiros;
- identificacao de entrada e saida;
- deteccao de passageiros em pe;
- alerta de passageiros nao previstos;
- fallback manual pelo monitor.

## PWAs operacionais

Os frontends oficiais pertencem ao repositorio `VEREDAS-PWA`. Neste repositorio ficam somente as capacidades locais que eles consomem.

### Motorista

- iniciar viagem;
- finalizar viagem;
- navegar pela rota;
- receber alertas operacionais.

### Monitor

- acompanhar embarque e desembarque;
- validar presencas;
- tratar ocorrencias;
- responder a alertas de seguranca.

## Fronteira de repositorios

- `VEREDAS-PWA`: experiencia visual, assets, navegacao e empacotamento PWA;
- `VEREDAS-Edge`: contexto local, sincronizacao offline, telemetria e suporte operacional embarcado.

## Responsabilidades de sincronizacao

O Edge deve publicar posteriormente ao Core:

- eventos operacionais;
- presencas confirmadas;
- ocorrencias e tratativas;
- leituras de sensores;
- telemetria;
- evidencias de auditoria necessarias.

## Seguranca e privacidade

Diretrizes iniciais para o Edge:

- criptografia local de dados sensiveis;
- retencao minima de imagens;
- controle de acesso local;
- sincronizacao segura com o Core;
- protecao de dados biometricos;
- operacao resiliente em ambientes com conectividade intermitente.

## Roadmap inicial do Edge

### Fase 1

- API local;
- Wi-Fi local;
- sincronizacao basica;
- GPS;
- integracao com PWAs operacionais do repositorio `VEREDAS-PWA`.

### Fase 2

- telemetria e sensores;
- operacao offline robusta;
- suporte a armazenamento local e auditoria.

### Fase 3

- reconhecimento facial;
- contagem de passageiros;
- modelos de visao computacional com OpenCV, YOLO e ONNX Runtime.