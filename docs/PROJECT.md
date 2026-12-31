# Project status

**Stage** — CS advising prototype. Milestone 0 establishes the engineering workflow. The next planned work is A1 in the [roadmap](ROADMAP.md). No application feature or deployment is part of milestone 0.

## What works today

- The Advisor Console at `/` uploads PDF, TXT and Markdown sources with metadata. Process Source extracts and indexes them. Manual extraction and indexing are still available.
- Indexed Evidence searches passages. Advisor Sandbox tests generated answers. The Student View at `/student` shows a conversation, but sends each question independently through a Next.js proxy.
- PostgreSQL stores document metadata, vectors and query records. Feedback tables exist without an end-to-end review workflow.
- The backend provides local and external storage and embedding options. See [architecture](ARCHITECTURE.md) and [retrieval behavior](RAG.md).

## Boundaries

This prototype cannot decide graduation, registration, prerequisites or personal degree progress. It has no student profile, transcript integration, official degree audit, planner or agent tools. A degree audit option in the upload menu does not make personal records safe to ingest.

The two views share a backend without application-level role checks. Indexed material can be retrieved before review. Student queries can mix catalog years. Citation support is unverified. Keep real data and public rollout out of scope until the [release criteria](ROADMAP.md) are met.

## Continuity

Start with [AGENTS.md](../AGENTS.md). Use the roadmap for sequence, acceptance and remaining work. Use Git and PRs for historical evidence. The earlier local Phase 1 notes are not needed to resume from a clean checkout. No hosted CI run, production access policy, provider quality or production readiness is implied by local checks.
