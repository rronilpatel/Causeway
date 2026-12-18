export DOCKER_BUILDKIT := 0

.PHONY: build up down logs pull-model psql shell-backend shell-frontend dev clean migrate upgrade

# ── Build ──────────────────────────────────────────────
build:
	docker compose build

# ── Start / Stop ───────────────────────────────────────
up:
	docker compose up -d

up-dev:
	docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d

down:
	docker compose down

stop:
	docker compose stop

clean:
	docker compose down -v --remove-orphans

# ── Logs ───────────────────────────────────────────────
logs:
	docker compose logs -f

logs-backend:
	docker compose logs -f backend

logs-ollama:
	docker compose logs -f ollama

# ── Ollama ─────────────────────────────────────────────
pull-model:
	@echo "Pulling model into Ollama..."
	docker compose exec ollama ollama pull $${OLLAMA_MODEL:-gemma4:e2b}

list-models:
	docker compose exec ollama ollama list

# ── Database ───────────────────────────────────────────
psql:
	docker compose exec postgres psql -U $${POSTGRES_USER:-causeway} -d $${POSTGRES_DB:-causeway}

migrate:
	docker compose exec backend alembic revision --autogenerate -m "$(msg)"

upgrade:
	docker compose exec backend alembic upgrade head

downgrade:
	docker compose exec backend alembic downgrade -1

history:
	docker compose exec backend alembic history

# ── Shells ─────────────────────────────────────────────
shell-backend:
	docker compose exec backend bash

shell-frontend:
	docker compose exec frontend sh

shell-ollama:
	docker compose exec ollama sh

# ── Status ─────────────────────────────────────────────
ps:
	docker compose ps

# ── Validate ───────────────────────────────────────────
validate:
	docker compose config --quiet
	@echo "Compose file is valid"
