# VEREDAS Edge

Estrutura inicial do ambiente embarcado do Core de Mobilidade Publica Inteligente.

## Estrutura

- `apps/local-api`: API local executada no dispositivo embarcado.
- `apps/pwa-motorista`: interface operacional do motorista.
- `apps/pwa-monitor`: interface operacional do monitor.
- `apps/edge-admin`: painel local de administracao e suporte.
- `docs`: documentacao funcional e arquitetural do Edge.
- `edge`: capacidades operacionais embarcadas.
- `infra`: componentes locais de suporte a execucao offline.

## Stack inicial

- API local em Node.js puro para operacao offline inicial.
- PWAs estaticas para motorista, monitor e edge admin.
- MQTT local via `docker-compose.yml`.

## Subida local

1. Copiar `.env.example` para `.env` se quiser customizar portas.
2. Subir os servicos com `docker compose up --build`.
3. Acessar a API local em `http://localhost:9080/health`.
4. Acessar os PWAs em `http://localhost:4300`, `http://localhost:4301` e `http://localhost:4302`.

## Documentacao

- arquitetura em `docs/arquitetura`;
- operacao offline em `docs/operacao`;
- sincronizacao com Core em `docs/sincronizacao`;
- interfaces em `docs/interfaces`.