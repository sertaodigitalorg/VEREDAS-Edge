DC := docker compose

.PHONY: up down up-all down-all restart-all status logs \
	up-local-api down-local-api up-pwa-motorista down-pwa-motorista up-pwa-monitor down-pwa-monitor up-edge-admin down-edge-admin up-mqtt down-mqtt

up: up-all

down: down-all

up-all:
	$(DC) up -d --build

down-all:
	$(DC) down

restart-all:
	$(MAKE) down-all
	$(MAKE) up-all

status:
	$(DC) ps -a

logs:
	$(DC) logs --tail=120

up-local-api:
	$(DC) up -d --build local-api

down-local-api:
	$(DC) stop local-api

up-pwa-motorista:
	$(DC) up -d --build pwa-motorista

down-pwa-motorista:
	$(DC) stop pwa-motorista

up-pwa-monitor:
	$(DC) up -d --build pwa-monitor

down-pwa-monitor:
	$(DC) stop pwa-monitor

up-edge-admin:
	$(DC) up -d --build edge-admin

down-edge-admin:
	$(DC) stop edge-admin

up-mqtt:
	$(DC) up -d mqtt

down-mqtt:
	$(DC) stop mqtt