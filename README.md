# Causeway - Local Development Stack

AI-driven requirements intelligence workspace. Runs entirely locally via Docker/Podman.

## Quick Start

```bash
# 1. Clone and enter the directory
cd causeway

# 2. Copy environment config (edit if needed)
cp .env.example .env

# 3. Start the full stack
make up

# 4. Access the services
#    Frontend:   http://localhost:3000
#    Backend:    http://localhost:8000
#    Ollama:     http://localhost:11434
#    PostgreSQL: localhost:5432
#    ChromaDB:   http://localhost:8100
```

First startup pulls the Gemma model (~2GB) and initializes the database. Subsequent starts are fast.

## Services

| Service | Port | Description |
|---|---|---|
| `backend` | 8000 | FastAPI + LangGraph orchestration engine |
| `frontend` | 3000 | NextJS dashboard (upload, chat, preview) |
| `ollama` | 11434 | Local LLM inference (Gemma) |
| `postgres` | 5432 | Session state & metadata storage |
| `chromadb` | 8100 | Vector store for RAG document embeddings |

## Development

### Hot Reload (Recommended)

```bash
make up-dev
```

This uses `docker-compose.dev.yml` to enable:
- Backend: `uvicorn --reload` for auto-restart on code changes
- Frontend: `npm run dev` for NextJS hot reload

Code is volume-mounted from `./backend` and `./frontend` into the containers.

### Common Commands

```bash
make logs              # Tail all service logs
make logs-backend      # Tail backend only
make psql              # Open PostgreSQL CLI
make shell-backend     # Shell into backend container
make pull-model        # Manually pull/refresh the LLM model
make ps                # Show running containers
make down              # Stop all services
make clean             # Stop and remove all data (fresh start)
```

## Configuration

All settings are in `.env`. Key variables:

| Variable | Default | Description |
|---|---|---|
| `OLLAMA_MODEL` | `gemma4:e2b` | LLM model to use |
| `POSTGRES_DB` | `causeway` | Database name |
| `BACKEND_PORT` | `8000` | Backend API port |
| `FRONTEND_PORT` | `3000` | Frontend port |

## Architecture

```
┌─────────────┐     ┌─────────────┐
│   NextJS    │────▶│   FastAPI   │
│  Frontend   │     │   Backend   │
└─────────────┘     └──────┬──────┘
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
        ┌──────────┐ ┌──────────┐ ┌──────────┐
        │ Ollama   │ │ Postgres │ │ ChromaDB │
        │ (Gemma)  │ │ (State)  │ │ (RAG)    │
        └──────────┘ └──────────┘ └──────────┘
```

## GPU Support (Optional)

For faster LLM inference, uncomment the GPU section in `docker-compose.yml` under the `ollama` service. Requires NVIDIA Container Toolkit.

## Podman Compatibility

```bash
alias docker=podman
alias docker-compose=podman-compose
make up
```
