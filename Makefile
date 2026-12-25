DC := docker compose

.PHONY: up down up-all down-all restart-all status logs \
	up-local-api down-local-api up-edge-admin down-edge-admin up-mqtt down-mqtt \
	validate-docs test-docs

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

up-edge-admin:
	$(DC) up -d --build edge-admin

down-edge-admin:
	$(DC) stop edge-admin

up-mqtt:
	$(DC) up -d mqtt

down-mqtt:
	$(DC) stop mqtt

validate-docs:
	python3 .github/scripts/validar_documentacao.py

test-docs:
	python3 -m unittest discover -s .github/tests -p 'test_validar_documentacao.py' -v
