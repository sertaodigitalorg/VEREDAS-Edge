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

## Execucao em duas stacks Docker no WSL

- o Core roda na stack `veredas-core` em `c:/VEREDAS/VEREDAS-Core`;
- o Edge roda na stack `veredas-edge` em `c:/VEREDAS/VEREDAS-Edge`;
- as duas stacks sao independentes, cada uma com seu proprio `docker compose`;
- o Edge fala com o Core pela porta publicada do host, usando `http://host.docker.internal:8000/api/v1/sync` como default dentro do container.
- o script unificado `c:/VEREDAS/scripts/wsl-stacks.ps1` ou `bash /mnt/c/VEREDAS/scripts/wsl-stacks.sh` sobe e inspeciona as duas stacks.
- o `Makefile` da stack Edge padroniza subida e parada individual de cada servico.

## Subida local

1. Copiar `.env.example` para `.env` se quiser customizar portas.
2. Subir os servicos do Edge com `docker compose up --build`.
3. Acessar a API local em `http://localhost:9080/health`.
4. Acessar os PWAs em `http://localhost:4300`, `http://localhost:4301` e `http://localhost:4302`.

## Makefile da stack Edge

Use dentro do WSL em `c:/VEREDAS/VEREDAS-Edge`:

- `make up-all`
- `make down-all`
- `make status`
- `make logs`
- `make up-local-api`, `make down-local-api`
- `make up-pwa-motorista`, `make down-pwa-motorista`
- `make up-pwa-monitor`, `make down-pwa-monitor`
- `make up-edge-admin`, `make down-edge-admin`
- `make up-mqtt`, `make down-mqtt`

## Script unificado no WSL

- `powershell -ExecutionPolicy Bypass -File c:/VEREDAS/scripts/wsl-stacks.ps1 up`
- `powershell -ExecutionPolicy Bypass -File c:/VEREDAS/scripts/wsl-stacks.ps1 status`
- `powershell -ExecutionPolicy Bypass -File c:/VEREDAS/scripts/wsl-stacks.ps1 logs`

## Documentacao

- arquitetura em `docs/arquitetura`;
- operacao offline em `docs/operacao`;
- sincronizacao com Core em `docs/sincronizacao`;
- interfaces em `docs/interfaces`.