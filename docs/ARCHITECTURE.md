# Architecture today

The [root guide](../README.md) covers local startup. FastAPI generates the request and response reference at `/docs` and `/openapi.json`. Keep schemas in [backend/app/schemas](../backend/app/schemas/rag.py) authoritative and synchronize the [frontend types](../frontend/lib/types.ts) when they change.

## Request paths

| Entry point | Path through the application | State and failure boundaries |
| --- | --- | --- |
| Advisor Console at `/` | Browser → [API client](../frontend/lib/api.ts) → FastAPI | The browser needs CORS for cross-origin calls. Tab progress and the current upload live in React state. Refresh does not restore a source list. |
| Student View at `/student` | Browser → [Next.js proxy](../frontend/app/api/student/ask/route.ts) → FastAPI `POST /rag/ask` | The proxy forwards the request body and strips document and chunk IDs from successful source references. It does not authorize a role. Each turn sends a standalone question. |
| Health check | `GET /health` → [FastAPI](../backend/app/main.py) | A successful response shows the process can answer. It does not probe the database, storage or models. |

The shared fetch helper defaults to 35 seconds for each request, including the browser and proxy calls. The proxy declares a 60-second maximum duration. A client timeout does not establish whether server work completed.

## Document lifecycle

1. [Document routes](../backend/app/api/documents.py) read the entire upload, store the original and insert metadata with status `uploaded`.
2. The preferred `POST /documents/{document_id}/process` marks processing, extracts text, writes extracted content, builds vectors, replaces that document's chunks and marks it ready synchronously. Failures can leave earlier chunks in place.
3. Advanced `/extract` and `/chunk` operations remain in use. Extraction alone also sets `ready`. The status does not prove indexing or approval. Search excludes archived documents and can still include older chunks from other states.
4. [Retrieval and generation](RAG.md) read database chunks. No separate review or publication transaction exists.

## Data and operational boundaries

- [SQLAlchemy models](../backend/app/db/models.py) represent documents, chunks, query logs and feedback. Alembic migrations manage PostgreSQL with pgvector. Local storage or a backend-only Supabase bucket holds originals and extracted text.
- [Settings](../backend/app/core/config.py) read backend environment variables. External embeddings can send text to a provider. Generation sends the question and context to Groq. Query logs persist independently of browser memory.
- Use the [backend](../backend/DEPLOYMENT.md) and [frontend](../frontend/DEPLOYMENT.md) runbooks for configuration. The browser gets a public API URL only. CORS controls browser origins and does not enforce user roles.

Record major changes in [decisions](decisions/README.md). See [A, B and G](ROADMAP.md) for access control, approved versions and reliability work.
