# Working on uniAdvisor

## Start or resume

1. Read [current scope](docs/PROJECT.md) and the [roadmap](docs/ROADMAP.md). Inspect `git status -sb`, recent commits, and relevant branches and open PRs when available. Compare with the latest available main before resuming old work. Preserve staged, unstaged and untracked files.
2. For “continue”, resume the first eligible unchecked item, including any in-progress PR. Check dependencies and user scope first. Respect a planning-only request. Do not infer permission to publish, merge, deploy, migrate a shared database or use real student records.
3. Read relevant component guides and decisions. Check actual routes, schemas and tests when documentation disagrees. State the intended outcome, acceptance checks, affected docs and boundaries before a substantial change.

## Model selection and reasoning limits

Apply these settings to the coordinator wherever configurable. Set the model and reasoning effort explicitly for every subagent. The default effort is also the maximum for each model. Never exceed it.

| Model | Default and maximum effort | Responsibilities |
| --- | --- | --- |
| GPT-6.3 Astra (`gpt-6.3-astra`) | Medium | Coordinate work, plan architecture, design security and RAG behavior, evaluate answers and review critical changes. |
| GPT-6.2 Sol (`gpt-6.2-sol`) | High | Implement backend and frontend changes, migrations and retrieval logic. Handle tests, debugging, refactoring and routine code review. |
| GPT-6.1 Terra (`gpt-6.1-terra`) | High | Support UI development with visual review, browser testing, responsive layout checks and accessibility evaluation. |

Use Astra and Sol primarily. Bring in Terra when visual or browser evidence adds value. Keep Luna disabled unless the user explicitly requests it. Keep routine documentation and Git work with the active coordinator. If a requested setting is unavailable, disclose the limitation and avoid claiming a model switch.

## Subagent workflow

- Work on one milestone at a time. Use a single agent by default, especially for small changes. Delegate only when independent work justifies coordination. Allow at most three concurrent subagents plus the coordinator. Subagents must not delegate further.
- The coordinator owns scope, architecture, integration and final decisions. Assign each subagent a specific outcome, acceptance checks and either a read-only brief or explicit file ownership.
- Run independent investigations and reviews in parallel. Before parallel implementation, settle shared API contracts and assign non-overlapping files, including tests and documentation. Sequence dependent changes and edits to the same file. Run final integration tests after combining the work.
- Each subagent reports findings, changed files, checks and results, risks and unresolved issues. The coordinator independently reviews the combined diff, reconciles documentation and verifies the integrated result against the acceptance criteria.
- Only the coordinator may commit, push, manage PRs or merge, within the user's authorization.

## Make a focused change

- Use descriptive names such as `docs/project-workflow`, `feat/source-library` or `fix/source-filter`. Never prefix branches, pushed refs, commits or PR titles with Codex.
- Reuse existing services, UI components and configuration. Keep FastAPI routes thin, use typed request and response contracts, and keep provider integrations behind service interfaces. Keep frontend types aligned with the API. Add a regression test for changed behavior.
- Use synthetic fixtures. Never commit secrets, uploads, student records or raw production logs. Keep credentials server-side. Preserve academic boundaries and distinguish a source match from verified support.
- Separate unrelated cleanup. Record significant trade-offs in [decisions](docs/decisions/README.md). Avoid progress diaries and per-task documents.

## Before handoff

- Run the applicable [checks](docs/TESTING.md), inspect the diff and review for regressions, unnecessary duplication and obsolete instructions. Record actual results, skips, limitations and any untested paths.
- Assess documentation impact on every change. Update affected guides in the same PR. If none apply, explain why in the PR. Keep setup in component READMEs, deployment in component runbooks, system behavior in architecture and retrieval guides, and future work in the roadmap.
- Update PROJECT and ROADMAP for milestone or scope changes. Only check off work with evidence against its acceptance criteria. Record remaining work and the next eligible step. Keep planned behavior out of current-state instructions.
- Use the [PR template](.github/pull_request_template.md). Review changes and checks before an authorized merge. Verify the resulting repository state after merging. Report blockers honestly.
