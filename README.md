# AI Customer Support Agent

An AI-assisted customer support platform with a FastAPI backend, grounded knowledge-base retrieval, conversation history, support tickets, and human escalation.

> **Current milestone:** runnable MVP scaffold. The deterministic retrieval and response provider work without paid credentials; optional OpenAI-compatible chat generation can be enabled with environment variables. This is not a production-hardened service.

## Features

- Customer chat API with session/conversation history
- Knowledge-base search over seeded support articles
- Grounded answers with source references and a safe fallback when evidence is weak
- Optional OpenAI-compatible LLM provider; local deterministic mode remains available
- Ticket creation and human escalation
- Basic ticket listing and status updates for support operators
- Health endpoint, structured Pydantic schemas, and CORS configuration
- SQLite by default for a zero-friction local run; PostgreSQL URL supported
- Docker Compose, pytest tests, and example environment configuration

## Architecture

```text
Browser / API client
       |
       v
 FastAPI routes
   |       |
   |       +---- Conversation & ticket services ---- SQLAlchemy
   |
   +------------ Retrieval service ---- seeded knowledge articles
                      |
                      +---- Response provider
                              |-- deterministic local provider
                              +-- optional OpenAI-compatible API
```

The first version intentionally keeps retrieval transparent and easy to inspect. For a larger knowledge base, replace the simple keyword retriever with embeddings + a vector database and add document ingestion jobs.

## Quick start

### Requirements

- Python 3.11+
- Optional: Docker and Docker Compose
- Optional: an OpenAI-compatible API key for generated answers

### 1. Configure

```bash
cp .env.example .env
```

The defaults work locally. To enable LLM responses, set `LLM_API_KEY`, and optionally update `LLM_BASE_URL` and `LLM_MODEL`.

### 2. Install and run the API

From the repository root:

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1

python -m pip install -r backend/requirements.txt
uvicorn app.main:app --app-dir backend --reload
```

API: http://localhost:8000  
Swagger docs: http://localhost:8000/docs  
Health: http://localhost:8000/health

### 3. Run with Docker

```bash
docker compose up --build
```

## API overview

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Liveness check |
| POST | `/api/v1/chat` | Ask a support question |
| GET | `/api/v1/conversations/{conversation_id}` | Read conversation history |
| POST | `/api/v1/tickets` | Create a support ticket |
| GET | `/api/v1/tickets` | List tickets |
| PATCH | `/api/v1/tickets/{ticket_id}` | Update ticket status |

### Chat example

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "How can I reset my password?",
    "customer_email": "customer@example.com"
  }'
```

The response includes an answer, conversation ID, escalation recommendation, and source article references.

### Create a ticket

```bash
curl -X POST http://localhost:8000/api/v1/tickets \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "Unable to access my account",
    "description": "Password reset did not work.",
    "customer_email": "customer@example.com",
    "priority": "high"
  }'
```

## Project structure

```text
backend/
  app/
    api/routes/       # HTTP endpoints
    core/             # settings and database
    models/           # SQLAlchemy models
    schemas/          # request / response contracts
    services/         # retrieval, chat, ticket logic
    main.py
  tests/
knowledge_base/       # starter support articles
docs/                 # architecture and API notes
```

## Configuration

See `.env.example`. Important variables:

- `DATABASE_URL`: defaults to local SQLite; use a PostgreSQL SQLAlchemy URL for PostgreSQL
- `LLM_API_KEY`: optional provider API key
- `LLM_BASE_URL`: optional OpenAI-compatible API base URL
- `LLM_MODEL`: model name understood by that provider
- `CORS_ORIGINS`: comma-separated browser origins

Never commit real API keys or production secrets.

## Tests

```bash
python -m pip install -r backend/requirements.txt
pytest backend/tests -q
```

## Roadmap

- [ ] PDF / DOCX knowledge ingestion with file validation
- [ ] Embedding-based retrieval and vector store
- [ ] Authentication, roles, and tenant isolation
- [ ] Operator dashboard and live handoff
- [ ] Rate limiting, audit logs, and PII handling
- [ ] PostgreSQL migrations with Alembic
- [ ] CI pipeline and deployment configuration
- [ ] Retrieval and answer-quality evaluation suite

## Security notes

This repository is an educational MVP. Before exposing it publicly, add authentication and authorization, rate limits, request-size limits, secrets management, stricter CORS, privacy controls, retention policies, database migrations, and operational monitoring. Ticket endpoints are intentionally unauthenticated in this starter and must be protected before production use.
