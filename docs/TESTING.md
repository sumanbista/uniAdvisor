# Verification guide

Run checks against disposable resources. No production credentials, real student records or deployed services are needed for baseline CI. See [setup](../README.md) for prerequisites.

## Automated checks

From the repository root with the development dependencies installed:

```bash
python3 .github/check_docs.py
git diff --check
.venv/bin/python -m compileall -q backend
HF_HUB_OFFLINE=1 .venv/bin/python -m pytest -q -rs
```

The documentation check verifies required files and simple repository-relative inline Markdown file links. It ignores fenced examples, external sites and heading fragments. Reviewers must still compare prose against actual behavior. Check staged diffs with `git diff --cached --check` when applicable.

The optional real embedding test may skip without cached model weights. Record the reason. A pass using fake sessions and model providers does not establish live SQL, storage or answer quality.

From `frontend/` in a clean checkout:

```bash
npm ci
npm run lint
./node_modules/.bin/tsc --noEmit --incremental false
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000 npm run build
```

Use an isolated copy for a clean install if preserving existing dependencies or a running development server. The localhost URL above is for validation only.

[GitHub Actions](../.github/workflows/ci.yml) runs the documentation, backend and frontend jobs on PRs, pushes to main and manual dispatch. The Linux backend job installs CPU PyTorch before the development package and keeps model downloads offline. The workflow has read-only repository access and no deployment or migration step.

## Select evidence for a change

| Change | Local evidence in addition to reviewing the diff |
| --- | --- |
| Documentation or CI | Run the link check, verify commands and inspect the workflow. Run affected jobs when changing CI. |
| Backend or contracts | Compile and run pytest. Check generated OpenAPI against TypeScript consumers. Exercise migrations only on a disposable database. |
| UI or proxy | Lint, type-check and build. Check the changed journey at desktop and phone widths, keyboard focus, loading, empty, success and error states. |
| Retrieval or provider | Run backend checks and the [evaluation protocol](RAG.md). Record expected and retrieved passages, cited claims, year and refusal behavior separately. |
| Deployment | Use the corresponding [backend](../backend/DEPLOYMENT.md) or [frontend](../frontend/DEPLOYMENT.md) smoke test in an authorized environment. |

## Manual demo checks

1. With a disposable database and synthetic CS source, upload and process a known requirement. Check passage count and metadata. Find its exact text in Indexed Evidence.
2. Ask about the requirement in Advisor Sandbox. Compare the answer and every cited number to the passage. Report mismatches even if the request succeeded.
3. Repeat in Student View. Check the request goes through the student proxy and the response omits technical source IDs. Try “Can I graduate?” and review the refusal and any contradictory match indicators.
4. Select a starter, edit it and submit. Exercise offline recovery using an isolated preview. Record keyboard focus, draft state and available actions. Do not interrupt shared services.
5. Attach sanitized evidence to the PR. Record revision, environment, commands, actual outcomes, skips and unresolved issues. Do not link machine-local temporary paths.

Automated browser, accessibility, live pgvector, load and evaluation suites remain [planned](ROADMAP.md). These manual checks do not certify a public release.
