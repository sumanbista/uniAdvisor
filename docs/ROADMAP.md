# uniAdvisor roadmap and audit register

**Completed** — Milestone 0 establishes the documentation and engineering workflow. **Next** — A1, define the pilot boundary and access matrix. Milestones A–G are planned. This roadmap does not authorize a release.

Start with [project scope](PROJECT.md) and [working agreements](../AGENTS.md). Work in order unless dependencies below allow parallel progress. A checkbox means the change and its acceptance evidence have been reviewed. Link the PR or verification record when closing future items. Carry open failures forward explicitly.

## Audit baseline

The review of `43a5a92` covered code, the advisor UI at 1280px, the student UI at 375 × 812, a deliberately offline request, and two controlled service tests. The original run had 91 passing backend tests and one optional skip. Lint and types passed. The six journey observations are recorded under D and E so this plan stands alone without local screenshots.

**Release assessment** — suitable for a controlled demo using public or synthetic materials. Application access controls, source approval and answer verification block a public student release. The review did not establish production protections, live model accuracy, real database and storage reliability, load capacity or accessibility compliance. Simulated answers demonstrate missing checks, not error rates.

Keep the focused CS scope, separate advisor inspection and student question experiences, restrained academic styling, labeled controls, skip link, keyboard-friendly tabs, editable prompts and polite chat log. Preserve FastAPI, Next.js, SQLAlchemy, Alembic, pgvector, page-aware extraction, document-local deduplication, provider interfaces and the one-action processing path unless evidence justifies a change.

## 0 · Engineering foundation

Scope limited to repository documentation and workflow. No application behavior changes.

- [x] **0.1** Reconcile setup, routes, validation and deployment guides. Preserve ignored historical notes and make the shared handbook available in a clean checkout.
- [x] **0.2** Establish [agent and contributor instructions](../AGENTS.md), [current state](PROJECT.md), [architecture](ARCHITECTURE.md), [retrieval rules](RAG.md), [test guide](TESTING.md) and [decision format](decisions/README.md).
- [x] **0.3** Capture findings, sequence, deferred scope and release criteria here. Include documentation impact, evidence and risk in the [PR template](../.github/pull_request_template.md).
- [x] **0.4** Define [CI](../.github/workflows/ci.yml) for handbook links, backend compilation and pytest, frontend lint, types and build. Verify locally in isolation. Confirm the hosted run on the first PR. Required branch checks are a separate repository setting.

**Local exit** — a fresh contributor can find the next item, reproduce the checks and identify which docs to update. CI configuration alone does not prove a hosted run passed.

## A · Protect access and student data

**Priority** — release blocker. Start before using real student information.

- [ ] **A1 · Pilot and permissions.** Choose one CS program, catalog year, source owner and advisor reviewer. Record a role matrix for students, advisors, publishers and administrators, including who can approve a source. Identify provider data flows and verify any infrastructure protections. Decide how sign-in and server-side authorization will work.
- [ ] **A2 · Enforce access.** Both views share unguarded APIs. Protect upload, process, extract, chunk, raw search and management operations at the backend. Restrict student questions to permitted sources and allowed filters. The proxy currently forwards the body and removes only two IDs. Define an explicit student response contract. Test allowed and denied requests directly and via the proxy.
- [ ] **A3 · Minimize personal data.** Remove personal degree audits from shared ingestion and prevent indexing personal records. Account for questions, normalized copies, answers, passages sent to providers and operational logs. Establish notice before submission, identifier guidance, access, retention, expiry and deletion. Verify deletion with synthetic records. Do not equate standalone chat with no storage.
- [ ] **A4 · Bound resource use.** Upload currently reads the whole file. Set and enforce file size, supported type, question length, request and rate limits. Bound memory use and reject invalid input before expensive provider operations. Test oversized input, quota errors and clear user recovery.

**Exit** — role tests pass, no unauthorized corpus changes or personal records in the shared index, and privacy practices have been verified against actual storage and providers.

## B · Manage source versions and publication

**Depends on** A1–A2 for ownership and authority. **Priority** — release blocker.

- [ ] **B1 · Persistent library.** Replace session-only visibility with a searchable document list, owner, year, version, status, counts, timestamps and errors. Resume after refresh or navigation. Detect duplicate files across uploads while preserving within-document deduplication.
- [ ] **B2 · Accurate lifecycle.** Separate draft, extracting, indexed, reviewed, published, failed, superseded and archived states as needed. Manual extraction currently says ready before indexing. Make review explicit and record who approved which version. Restrict student retrieval to approved applicable versions. Preserve advanced extraction and indexing for authorized troubleshooting.
- [ ] **B3 · Replacement and recovery.** Search currently excludes only archived documents. Old chunks may survive failed processing. Replace versions atomically, support archive and rollback, and preserve the previous approved version on failure. Exercise conflicting years, concurrent processing and restoration.
- [ ] **B4 · Processing reliability.** Synchronous work can outlast the 35-second client timeout. Persist job status, reconcile after disconnect, support safe retry and progress, and avoid displaying the same error twice. Measure large PDFs and concurrent loads. Adopt a background worker if those measurements warrant it.

**Exit** — an advisor can add, leave, resume, index, verify, publish, replace, roll back and retire a source. Students see only the correct approved version throughout failure and retry.

## C · Verify retrieval and answers

**Depends on** B for publication and year-aware release tests. Begin synthetic evaluation after A1. **Priority** — release blocker.

- [ ] **C1 · Establish a baseline.** Build an advisor-reviewed set of roughly 100–200 questions with expected sources, pages, supported claims and decisions. Include CS requirements, electives, prerequisites, graduation, ambiguous questions, conflicting years, unsupported topics, out-of-domain questions and personal decisions. Track retrieval of expected passages, citation validity, claim support, correct refusals and unnecessary refusals separately.
- [ ] **C2 · Resolve scope.** Student filters currently specify department and program only. Show the applicable catalog year, clarify ambiguity, filter approved versions server-side and handle missing or conflicting rules explicitly. Test same-named documents from different years.
- [ ] **C3 · Rank evidence.** One acceptable match currently admits all remaining nonblank passages. Filter weak and duplicate passages. Compare adaptive evidence counts and hybrid keyword plus semantic retrieval against the existing baseline, especially for course codes. Verify model and fallback compatibility and define reindexing before changing embeddings.
- [ ] **C4 · Verify citations.** A simulated answer citing Source 99 passed with only one passage. Require valid references and check whether evidence supports each claim. Reject or qualify unsupported output. Separate retrieved passages from cited sources. Return approved excerpts, year, page and an authorized original-document link. Test absent, invalid and irrelevant citations.
- [ ] **C5 · Separate confidence and refusal.** A synthetic graduation question was refused with low confidence and 94% similarity. The ribbon still labels that a strong match. Remove student percentages, keep advisor diagnostics, suppress positive match indicators on refusals and distinguish sufficient, partial, missing and conflicting evidence. Test paraphrases beyond the fixed phrase list and differentiate correct refusals from provider failures.
- [ ] **C6 · Validate boundaries.** Align the backend decision with advisor and student presentation. Avoid a generic disclaimer triggering an extra review warning on every answer. Test unavailable generation, empty output, reasoning-only responses and requests for official decisions. Preserve concise, actionable escalation guidance.

**Exit** — no invalid references or wrong-year answers in the release suite. Report actual evaluation results, review unsupported claims and agree on quality thresholds with the advisor before rollout. A high similarity score cannot substitute for review.

## D · Student experience

**Depends on** A for privacy and access, B–C for verified answers. Layout and recovery tests can proceed independently.

- [ ] **D1 · Journey step 4, landing.** At phone width both navigation labels wrap and nine repetitive prompt cards push limits below the fold. Give students a distinct title and entry point, role-appropriate navigation, visible scope, catalog year, privacy and official-decision limits. Start with three or four suggestions and offer more on demand.
- [ ] **D2 · Step 5, starter selection.** Choosing a prompt removes the heading and examples and moves the composer into mostly blank space. Retain the layout until submission, preserve edit focus and a first-level heading, and test with a phone keyboard open.
- [ ] **D3 · Step 6, failure.** Offline submission clears the draft, loses focus and tells students to start the backend. Offer Retry and Edit question, preserve the question, announce the error and restore focus. Test offline, timeout and successful retry without duplicate turns.
- [ ] **D4 · Answer reading.** Present concise claim-linked evidence, an accessible source excerpt and relevant guidance. Avoid repeated warnings. Explain that follow-ups are independent. Test long answers, missing evidence, source navigation and refusals with keyboard, screen reader, zoom, contrast and responsive reflow.

**Exit** — students can ask, verify the applicable rule and recover from a failed request without technical help. Confirm on a physical phone as well as desktop.

## E · Advisor experience

**Depends on** B for durable state and C for evaluation. Retain separate inspection and testing tasks.

- [ ] **E1 · Journey step 1, add source.** The upload form dominates a three-column layout. A collapsed guide reserves a column and file selection appears twice. Make source health, pending reviews, failures and recent documents the default overview. Keep upload prominent, contextualize help, show file state once and preserve drafts across tabs.
- [ ] **E2 · Step 2, evidence.** Three numbered tabs compete with four checklist steps. The first step stays highlighted while browsing later tabs. Separate location from progress and use one numbering system. Carry document ID and year into removable filters, keep a visible search label and compare passages with original pages. A search with zero results currently marks review complete. Require explicit inspection of relevant evidence for the selected version.
- [ ] **E3 · Step 3, sandbox.** Carry the query and filters from search. Compare answers and evidence side by side, save test questions and expected answers, distinguish pass, fail, correct refusal, request failure and needs-review outcomes. Compare versions and flag missing information.
- [ ] **E4 · Feedback.** Connect feedback records to a review queue with ownership, resolution and retesting. Separate workspace settings from day-to-day review. Check permissions, empty states, keyboard navigation and narrow layouts.

**Exit** — an advisor can independently replace and verify a source, resume after refresh and reproduce a reported answer problem. A successful API response alone never marks evidence verified.

## F · Consolidation and maintainability

Handle small cleanups with the relevant feature. Keep broad refactors separate and covered by tests.

- [ ] **F1 · Forms.** Consolidate source options in DocumentUploadForm, RagSearchPanel and RagAskPanel. Share Field markup, filter state, evidence limits, validation, CS defaults and request construction. Keep search and answer actions distinct. Format long one-line controls.
- [ ] **F2 · Answers and contracts.** Consolidate reasoning-block removal in both answer cards and refusal construction in the backend. Avoid recomputing student display state. Align TypeScript and API response fixtures for absent snippet, text and refusal_reason fields. Keep internal reasons private. Share backend top-k rules.
- [ ] **F3 · Stale code.** Confirm references before removing SectionHeader, ConfidenceBadge and DocumentStatusHelp. Review write-only WorkflowProgress.extracted and message createdAt. Keep advanced extract and chunk actions, which are in use. Eliminate duplicate processing alerts and redundant advisor callouts with B4 and C6.
- [ ] **F4 · Test architecture.** Consolidate repeated FakeSession fixtures. Replace the production search branch selected by a chunks attribute with an explicit test boundary. Compare actual SQL behavior against fixtures in disposable PostgreSQL with pgvector.
- [ ] **F5 · Dependencies and records.** Reconcile pyproject.toml and backend/requirements.txt, including pgvector and pydantic-settings. Verify clean reproducible installs. Review the Starlette test client deprecation and browser data warning. Replace temporary design QA references with durable, sanitized evidence on future UI PRs. Keep documentation and examples aligned with verified behavior.

**Exit** — no removed behavior in regression tests, contracts agree, and clean installs reproduce the validated checks.

## G · Operational readiness and pilot

**Depends on** A–E and applicable F items for release. Add regression checks alongside earlier fixes.

- [ ] **G1 · Extend CI.** Milestone 0 introduces baseline CI. Add frontend component tests, browser journeys, accessibility regressions, migration and real pgvector integration, publication and retirement scenarios, provider failure fixtures and answer evaluation. Verify required checks on the hosted repository.
- [ ] **G2 · Observe failures.** Separate readiness from liveness. Measure processing failures, provider latency, timeout and retry rates, response time and cost without raw questions by default. Define alert owners, logging-failure behavior and recovery when a query log write fails.
- [ ] **G3 · Exercise deployment.** Verify real storage, database and provider configuration in an isolated environment. Load-test representative files and concurrent questions. Rehearse migration, backup, restore, publication rollback and incident response. Record operational limits in the runbooks.
- [ ] **G4 · Validate with people.** Run an observed, controlled pilot using approved materials. Measure independent task completion and where people get stuck in D and E. Record advisor sign-off, remaining risks and explicit release approval before expanding access.

**Release criteria** — access and retention verified, approved versions recoverable, evaluation criteria met, accessible journeys tested, operational recovery demonstrated and reviewers identified. CI success alone is insufficient.

## Deferred until evidence supports expansion

Chat memory, transcripts, student profiles, personalized degree audits, prerequisite and semester planning tools, registration decisions, new departments, additional model providers and multi-tool agents require their own scope and review. Avoid a framework rewrite, microservices or cosmetic dashboard expansion without a measured need.
