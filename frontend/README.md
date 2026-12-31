# uniAdvisor frontend

Next.js, TypeScript and Tailwind CSS with Radix-based UI components. Use Node.js 24 to match CI.

## Local development

From `frontend/` in a clean checkout:

```bash
npm ci
test -f .env.local || cp .env.example .env.local
npm run dev
```

Set `NEXT_PUBLIC_API_BASE_URL=http://localhost:8000` in `.env.local` for the [local backend](../backend/README.md). This is a public URL. Keep provider credentials, service role keys and database URLs out of the frontend.

## Routes

- **Advisor Console** at `/` calls FastAPI directly. Use Advising Sources → Process Source → Indexed Evidence → Advisor Sandbox. Advanced source actions still offer separate extraction and indexing. The current source and workflow progress are session UI state.
- **Student View** at `/student` uses `askStudentRag()` to send questions to `/api/student/ask`. The Next.js server forwards to `/rag/ask` and removes source document and chunk IDs. Each question stands alone, with CS department and program filters and five results by default. The backend logs queries.
- Selecting a starter fills the composer. Submission sends the question. A match ribbon measures retrieval similarity. See [answer limitations](../docs/RAG.md).

See [testing and demo checks](../docs/TESTING.md) and [Vercel configuration](DEPLOYMENT.md).
