# uniAdvisor

uniAdvisor is a Computer Science advising prototype. Advisors upload PDF, text or Markdown sources, inspect searchable passages and test answers. Students can ask standalone questions and see document references.

**Use synthetic or public demo materials only.** The application lacks role enforcement and a source publication gate. It logs questions and answers. A match score measures retrieval similarity. An advisor or registrar must confirm official academic decisions.

## Start locally

Use Python 3.11+ (CI uses 3.12), Node.js 24 with npm, and a disposable PostgreSQL database with pgvector available. From the repository root, create a virtual environment and install the development dependencies.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
```

If missing, create `.env` from [.env.example](.env.example). Set `COURSECOMPASS_DATABASE_URL` to the local database and confirm the target before migrating. Use local storage and local embeddings for a first run. The model may need a first download. Generation needs a backend `GROQ_API_KEY` and an available model. See [backend setup](backend/README.md) for alternatives.

```bash
.venv/bin/python -m alembic upgrade head
.venv/bin/python -m uvicorn backend.app.main:app --reload
```

In another terminal, follow [frontend setup](frontend/README.md). Open the [Advisor Console](http://localhost:3000/) to upload and process a source, inspect evidence and test a question. Try the [Student View](http://localhost:3000/student) with the same question. See [FastAPI's local API reference](http://localhost:8000/docs) for request and response schemas.

## Project handbook

| Need | Reference |
| --- | --- |
| Resume work and check scope | [Project status](docs/PROJECT.md) · [Audit and roadmap](docs/ROADMAP.md) |
| Understand the system | [Architecture](docs/ARCHITECTURE.md) · [Retrieval and answer behavior](docs/RAG.md) |
| Plan, test and review changes | [Workflow](AGENTS.md) · [Checks](docs/TESTING.md) · [Decision records](docs/decisions/README.md) |
| Configure a deployment | [Render backend](backend/DEPLOYMENT.md) · [Vercel frontend](frontend/DEPLOYMENT.md) |
