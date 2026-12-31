# Working on uniAdvisor

## Start or resume

1. Read [current scope](docs/PROJECT.md) and the [roadmap](docs/ROADMAP.md). Inspect `git status -sb`, recent commits, and relevant branches and open PRs when available. Compare with the latest available main before resuming old work. Preserve staged, unstaged and untracked files.
2. For “continue”, resume the first eligible unchecked item, including any in-progress PR. Check dependencies and user scope first. Respect a planning-only request. Do not infer permission to publish, merge, deploy, migrate a shared database or use real student records.
3. Read relevant component guides and decisions. Check actual routes, schemas and tests when documentation disagrees. State the intended outcome, acceptance checks, affected docs and boundaries before a substantial change.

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
