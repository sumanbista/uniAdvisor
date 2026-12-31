# Retrieval and answer behavior

This describes the implemented pipeline. See [milestone C](ROADMAP.md) for proposed changes.

## Evidence preparation

[Extraction](../backend/app/services/text_extraction.py) preserves PDF page markers. [Chunking](../backend/app/services/chunking.py) uses character windows (defaults 300 with 75 overlap), preferring natural breaks. It skips repeated normalized content within one document. This does not deduplicate separate uploads.

[Embedding providers](../backend/app/services/embeddings.py) support local sentence-transformers, Gemini and Hugging Face. Local MiniLM is the default. Vectors have 384 dimensions. Changing model families requires checking comparison quality and reindexing compatibility even when lengths agree. Test fallback behavior separately.

## Retrieval and generation

1. [Search](../backend/app/services/rag_search.py) embeds the query and ranks non-archived document passages by cosine distance. Score is one minus distance, clamped to 0–1. Requests default to five results and allow 1–20. Department and program default to Computer Science. Optional filters include source type, academic year and document ID.
2. [Answer generation](../backend/app/services/rag_answer.py) discards blank passages. It refuses listed high-impact phrases, absent evidence and a best score below 0.35. Matching is phrase-based. Other phrasings can escape this check.
3. If one passage clears the threshold, all remaining nonblank passages enter the prompt. Groq is asked to cite source numbers. The service returns references for every supplied passage without checking citation numbers or claim support. An empty answer at the service layer triggers refusal. Provider errors can instead surface as request failures.
4. The query log stores raw and normalized questions, answer, confidence category, chunk IDs, source count and refusal information. A failed log write can fail the request.

## Reading a response

| Signal | What the implementation measures |
| --- | --- |
| Numerical score | Rounded best similarity × 100, including refusals. Zero with no passages. |
| Confidence category | Low on refusal. High for a generated answer with at least two scores ≥ 0.75. Otherwise medium for a generated answer with evidence. |
| Student ribbon | Uses the numerical score when available. From 75 it says strong, from 35 partial, otherwise advisor review. The ribbon also renders on refusals. |
| Source list | Retrieval metadata, not verified citations. The ask schema omits excerpts, academic year and a document link. |
| Advisor note | A standard disclaimer accompanies every answer and currently triggers a second review callout. |

## Evaluation protocol

Use versioned synthetic or approved public fixtures. For each question record the catalog year, expected passage and page, supported claims, expected decision and the reason. Log model and retrieval settings with the evaluation. Compare retrieval, answer support and refusal behavior separately. A high similarity score alone cannot establish correctness.

The [test guide](TESTING.md) distinguishes existing checks from planned release evaluation. Keep audit examples in the [roadmap](ROADMAP.md) until regression tests cover them.
