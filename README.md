# VEREDAS Edge

Estrutura inicial do ambiente embarcado do Core de Mobilidade Publica Inteligente.

## Estrutura

- `apps/local-api`: API local executada no dispositivo embarcado.
- `apps/edge-admin`: painel local de administracao e suporte.
- `docs`: documentacao funcional e arquitetural do Edge.
- `edge`: capacidades operacionais embarcadas.
- `infra`: componentes locais de suporte a execucao offline.

## Stack inicial

- API local em Node.js puro para operacao offline inicial.
- `edge-admin` local para suporte e diagnostico embarcado.
- PWAs de motorista, monitor, aluno e paciente no repositorio dedicado `VEREDAS-PWA`, sem copia local dentro deste repositorio.
- MQTT local via `docker-compose.yml`.

## Execucao em duas stacks Docker no WSL

- o Core roda na stack `veredas-core` em `c:/VEREDAS/VEREDAS-Core`;
- o Edge roda na stack `veredas-edge` em `c:/VEREDAS/VEREDAS-Edge`;
- o VEREDAS-PWA roda separado e deve ser usado como frontend padrao em `https://github.com/sertaodigitalorg/VEREDAS-PWA.git`;
- as duas stacks sao independentes, cada uma com seu proprio `docker compose`;
- o Edge fala com o Core pela porta publicada do host, usando `http://host.docker.internal:8000/api/v1/sync` como default dentro do container.
- o script unificado `c:/VEREDAS/scripts/wsl-stacks.ps1` ou `bash /mnt/c/VEREDAS/scripts/wsl-stacks.sh` sobe e inspeciona as duas stacks.
- o `Makefile` da stack Edge padroniza subida e parada individual de cada servico.

## Subida local

1. Copiar `.env.example` para `.env` e ajustar portas e a URL do Core para o ambiente local. Se ja existir um `.env`, preserve os valores atuais. O Compose le esse arquivo automaticamente e o Git o ignora.
2. Subir os servicos do Edge com `docker compose up --build`.
3. Acessar a API local em `http://localhost:9080/health`.
4. Acessar o edge-admin em `http://localhost:4302`.
5. Subir VEREDAS-PWA para acessar portal-aluno, motorista, monitor e paciente (`http://localhost:4401` ate `http://localhost:4404`).

## Makefile da stack Edge

Use dentro do WSL em `c:/VEREDAS/VEREDAS-Edge`:

- `make up-all`
- `make down-all`
- `make status`
- `make logs`
- `make up-local-api`, `make down-local-api`
- `make up-edge-admin`, `make down-edge-admin`
- `make up-mqtt`, `make down-mqtt`

## Script unificado no WSL

- `powershell -ExecutionPolicy Bypass -File c:/VEREDAS/scripts/wsl-stacks.ps1 up`
- `powershell -ExecutionPolicy Bypass -File c:/VEREDAS/scripts/wsl-stacks.ps1 status`
- `powershell -ExecutionPolicy Bypass -File c:/VEREDAS/scripts/wsl-stacks.ps1 logs`

## Documentacao

- documentacao geral do workspace: [VEREDAS principal](https://github.com/sertaodigitalorg/VEREDAS/blob/main/README.md)
- governanca de contribuicoes: [docs/governanca-contribuicoes.md](docs/governanca-contribuicoes.md)
- indice geral: [docs/README.md](docs/README.md)
- arquitetura embarcada: [docs/arquitetura/edge-embarcado.md](docs/arquitetura/edge-embarcado.md)
- operacao offline: [docs/operacao/offline-first.md](docs/operacao/offline-first.md)
- cenarios especificos do Edge: [docs/operacao/cenarios-reais-teste.md](docs/operacao/cenarios-reais-teste.md)
- sincronizacao com Core: [docs/sincronizacao/edge-core.md](docs/sincronizacao/edge-core.md)
- interfaces operacionais: [docs/interfaces/edge-admin.md](docs/interfaces/edge-admin.md), [docs/interfaces/motorista.md](docs/interfaces/motorista.md), [docs/interfaces/monitor.md](docs/interfaces/monitor.md)
