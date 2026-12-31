# uniAdvisor Backend

uniAdvisor is a Computer Science advising prototype. Use synthetic or public demo materials only. See [project boundaries](../docs/PROJECT.md) and [architecture](../docs/ARCHITECTURE.md).

The goal of the project is to help students and advisors ask questions about academic documents such as course catalogs, four-year plans, major checksheets and degree requirement documents.

Phase 1 focuses on the RAG foundation for uploaded Computer Science advising documents and now includes a local Advisor Console and Student View in the frontend.

It supports:

* Document upload
* Unified document processing
* Text extraction
* Chunking
* Embedding generation
* pgvector-based semantic search
* Grounded answer generation
* Source references
* Refusal handling for unsupported academic decisions
* RAG query logging

Phase 1 does not include authentication, transcript access, prerequisite tools, official degree-audit logic, semester planning, or multi-tool agents yet.

---

## Project Purpose

Academic advising information is often spread across multiple PDFs, catalogs, plans, and requirement sheets. uniAdvisor is designed to make those documents searchable and easier to understand through a grounded RAG workflow.

The system is intentionally designed as more than a simple chatbot. It separates document storage, text extraction, chunking, embeddings, retrieval, answer generation, and safety behavior into clear backend services.

---

## Phase 1 Scope

### In Scope

* Computer Science department documents only
* Local document storage by default, with optional Supabase Storage for deployment
* PDF, TXT, and Markdown upload
* Text extraction
* Document chunking
* Embeddings using `sentence-transformers/all-MiniLM-L6-v2`
* PostgreSQL + pgvector storage
* Semantic search over document chunks
* Groq-backed grounded answer generation
* Source references
* Query logging
* Refusal behavior for weak or unsafe questions
* Backend tests

### Out of Scope

* User authentication
* Transcript access
* Student profiles
* Personalized degree audits
* Prerequisite checking
* Semester planning
* Course registration logic
* Multi-tool agents
* Advisor approval workflow

---

## Architecture Overview

```mermaid
flowchart TD
    A[Academic Document Upload] --> B[Document Storage]
    B --> C[Text Extraction]
    C --> D[Extracted Text File]
    D --> E[Chunking Pipeline]
    E --> F[Embedding Generation]
    F --> G[(PostgreSQL + pgvector)]

    H[User Question] --> I[RAG Search API]
    I --> J[Query Embedding]
    J --> G
    G --> K[Ranked Evidence Chunks]
    K --> L[Grounded Answer Generator]
    L --> M[Groq LLM Provider]
    M --> N[Answer with Sources]
    N --> O[(rag_queries Log)]
```

---

## Backend Flow

The Phase 1 backend follows this flow:

```text
upload document
→ process document
→ extract text
→ chunk text
→ generate embeddings
→ store chunks in pgvector
→ search chunks
→ generate grounded answer
→ return sources
→ log query
```

---

## Document Processing Pipeline

```mermaid
sequenceDiagram
    participant User
    participant API
    participant Storage
    participant Extractor
    participant Chunker
    participant Embedder
    participant DB

    User->>API: POST /documents/upload
    API->>Storage: Save uploaded file
    API->>DB: Create documents row

    User->>API: POST /documents/{id}/process
    API->>Extractor: Extract text from file
    Extractor->>Storage: Save extracted text
    API->>Chunker: Split extracted text
    Chunker->>Embedder: Generate embeddings
    API->>DB: Replace old chunks
    API->>DB: Update status to ready

    User->>API: POST /documents/{id}/extract
    API->>Extractor: Extract text from file
    Extractor->>Storage: Save extracted text
    API->>DB: Update status to ready

    User->>API: POST /documents/{id}/chunk
    API->>Chunker: Split extracted text
    Chunker->>Embedder: Generate embeddings
    API->>DB: Replace old chunks
    API->>DB: Store new document_chunks
```

The Advisor Console prefers `POST /documents/{id}/process` for day-to-day
source processing. `POST /documents/{id}/extract` and
`POST /documents/{id}/chunk` remain available for debugging, manual demos, and
backwards compatibility.

---

## RAG Answer Flow

```mermaid
sequenceDiagram
    participant User
    participant API
    participant Search
    participant DB
    participant Answer
    participant LLM

    User->>API: POST /rag/ask
    API->>Search: Retrieve relevant chunks
    Search->>DB: pgvector similarity search
    DB-->>Search: Ranked chunks
    Search-->>API: Evidence chunks
    API->>Answer: Build grounded prompt
    Answer->>LLM: Generate answer
    LLM-->>Answer: Grounded response
    Answer-->>API: Answer + sources
    API->>DB: Log rag_queries row
    API-->>User: Final answer
```

---

## Tech Stack

* Python
* FastAPI
* SQLAlchemy
* Alembic
* PostgreSQL
* pgvector
* pypdf
* sentence-transformers
* Groq API
* Optional Supabase Storage
* pytest

---

## Backend Services
All commands below assume you are running them from the project root.

```text
backend/app/api/documents.py        Document upload, extraction, and chunking routes
backend/app/api/rag.py              RAG search and ask routes

backend/app/services/document_storage.py
backend/app/services/text_extraction.py
backend/app/services/chunking.py
backend/app/services/embeddings.py
backend/app/services/rag_search.py
backend/app/services/rag_answer.py
backend/app/services/llm.py

backend/app/db/models.py            SQLAlchemy models
backend/app/db/types.py             pgvector SQLAlchemy type
backend/app/db/session.py           Database session helpers
backend/app/core/config.py          App configuration
```

---

## Database Overview

Phase 1 uses PostgreSQL with pgvector.

Core tables:

```text
documents
document_chunks
rag_queries
rag_feedback
```

### documents

Stores uploaded academic source file metadata.

Examples:

* Course catalog
* Four-year plan
* Major checksheet
* Degree audit
* Degree requirements

### document_chunks

Stores searchable text chunks and embeddings.

Each chunk includes:

* text
* embedding
* page number
* section title
* source type
* department
* program
* academic year
* content hash

### rag_queries

Stores user questions, answers, retrieved chunk IDs, confidence, source count, and refusal information.

### rag_feedback

Stores optional feedback on generated answers.

---

## API Endpoints

### Document APIs

```http
POST /documents/upload
POST /documents/{document_id}/process
POST /documents/{document_id}/extract
POST /documents/{document_id}/chunk
```

### RAG APIs

```http
POST /rag/search
POST /rag/ask
```

---

## Example Workflow

### 1. Upload a document

```http
POST /documents/upload
```

Supported file types:

```text
.pdf
.txt
.md
```

Required metadata:

```text
title
source_type
file
```

Optional metadata:

```text
department
program
academic_year
```

Defaults:

```text
department = Computer Science
program = Computer Science
```

---

For the standard workflow, call `POST /documents/{document_id}/process` once and proceed to step 4. Steps 2 and 3 are the manual alternative.

### 2. Extract text

```http
POST /documents/{document_id}/extract
```

This extracts readable text and stores it through the configured storage provider.

---

### 3. Chunk and embed

```http
POST /documents/{document_id}/chunk
```

This creates ordered chunks, generates content hashes, creates 384-dimensional embeddings, and stores rows in `document_chunks`.

---

### 4. Search chunks

```http
POST /rag/search
```

Example request:

```json
{
  "query": "What math courses are required for the Computer Science major?",
  "filters": {
    "department": "Computer Science",
    "program": "Computer Science"
  },
  "top_k": 5
}
```

---

### 5. Ask a grounded question

```http
POST /rag/ask
```

Example request:

```json
{
  "question": "What math courses are required for the Computer Science major?",
  "filters": {
    "department": "Computer Science",
    "program": "Computer Science"
  },
  "top_k": 5
}
```

The response includes the question, answer, confidence category, numerical match score, refusal flag, source references and advisor note. The query log is stored separately.

## Grounding and safety behavior

The backend checks selected high-impact phrases and evidence scores. Generated citations and claim support are not validated. See [retrieval rules and limitations](../docs/RAG.md) for the exact behavior.

## Environment Variables

Create a `.env` file based on `.env.example`.

Common settings include:

```text
COURSECOMPASS_DATABASE_URL=
GROQ_API_KEY=
COURSECOMPASS_GROQ_MODEL=
STORAGE_PROVIDER=local
COURSECOMPASS_DOCUMENT_STORAGE_DIR=
COURSECOMPASS_EXTRACTED_TEXT_DIR=
SUPABASE_URL=
SUPABASE_SERVICE_ROLE_KEY=
SUPABASE_STORAGE_BUCKET=uniadvisor-documents
COURSECOMPASS_ALLOWED_UPLOAD_EXTENSIONS=
COURSECOMPASS_CHUNK_SIZE=
COURSECOMPASS_CHUNK_OVERLAP=
COURSECOMPASS_CORS_ORIGINS=
EMBEDDING_PROVIDER=local
EMBEDDING_FALLBACK_PROVIDER=
EMBEDDING_DIMENSION=384
EMBEDDING_TIMEOUT_SECONDS=20
GEMINI_API_KEY=
GEMINI_EMBEDDING_MODEL=gemini-embedding-001
GEMINI_EMBEDDING_OUTPUT_DIMENSION=384
HF_API_KEY=
HF_EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
HF_EMBEDDING_URL=https://router.huggingface.co/hf-inference/models/sentence-transformers/all-MiniLM-L6-v2/pipeline/feature-extraction
```

`STORAGE_PROVIDER` defaults to `local`. Use local storage for development unless you are testing deployment-like persistence. `COURSECOMPASS_STORAGE_PROVIDER` is also accepted as a project-prefixed alias.

`EMBEDDING_PROVIDER` defaults to `local`, which lazy-loads `sentence-transformers/all-MiniLM-L6-v2` only when embeddings are actually generated. For Render production, set `EMBEDDING_PROVIDER=gemini` and `EMBEDDING_FALLBACK_PROVIDER=huggingface` so the backend does not load local `sentence-transformers` or `torch` model weights. Keep `EMBEDDING_DIMENSION=384` to match the existing pgvector schema.

Gemini production settings:

```text
EMBEDDING_PROVIDER=gemini
EMBEDDING_FALLBACK_PROVIDER=huggingface
EMBEDDING_DIMENSION=384
GEMINI_API_KEY=<backend-only-gemini-key>
GEMINI_EMBEDDING_MODEL=gemini-embedding-001
GEMINI_EMBEDDING_OUTPUT_DIMENSION=384
HF_API_KEY=<backend-only-hugging-face-key>
HF_EMBEDDING_URL=https://router.huggingface.co/hf-inference/models/sentence-transformers/all-MiniLM-L6-v2/pipeline/feature-extraction
```

Gemini falls back to Hugging Face only for recoverable provider failures such as rate limiting, timeout, network failure, or HTTP 500/502/503/504 responses. Bad requests, invalid keys, permission errors, malformed responses, and wrong vector dimensions fail clearly without silent fallback. `GEMINI_API_KEY` and `HF_API_KEY` are backend-only secrets and must never be exposed to frontend code or any `NEXT_PUBLIC_*` variable.

For Supabase Storage, set:

```text
STORAGE_PROVIDER=supabase
SUPABASE_URL=https://<project-ref>.supabase.co
SUPABASE_SERVICE_ROLE_KEY=<backend-only-service-role-key>
SUPABASE_STORAGE_BUCKET=uniadvisor-documents
```

`SUPABASE_SERVICE_ROLE_KEY` is backend-only and must never be exposed to frontend code, committed to the repo, or added to any `NEXT_PUBLIC_*` variable.

Supabase Storage uses one private bucket named `uniadvisor-documents`. Object paths are:

```text
uploads/{document_id}/{safe_filename}
extracted/{document_id}.txt
```

When `STORAGE_PROVIDER=supabase`, `documents.file_path` stores the uploaded object path such as `uploads/<document_id>/major-checksheet.pdf`. Search and Ask still use database chunks and do not read files from storage.

Manual Supabase setup:

1. Open the Supabase project.
2. Create a Storage bucket named `uniadvisor-documents`.
3. Keep the bucket private.
4. Copy the project URL into backend `SUPABASE_URL`.
5. Copy the service role key into backend `SUPABASE_SERVICE_ROLE_KEY` only.
6. Set `STORAGE_PROVIDER=supabase` in the backend deployment environment.

No frontend Supabase configuration is required for this phase.

---

## Running locally

Follow the [root setup](../README.md) from the repository root. Use the generated [API reference](http://localhost:8000/docs) for request schemas, the [test guide](../docs/TESTING.md) for validation and the [Render runbook](DEPLOYMENT.md) for deployment. Future changes are tracked in the [roadmap](../docs/ROADMAP.md).
