# ADR-004: Embedding Model — BAAI/bge-large-en-v1.5

## Context
Need a free, locally-runnable dense embedding model for the retrieval
pipeline's semantic search component.

## Decision
Use **BAAI/bge-large-en-v1.5** via `sentence-transformers`.

## Alternatives Considered
- **BGE-M3**: produces dense, sparse, and multi-vector (ColBERT-style)
  representations in a single model — genuinely elegant and would simplify
  the hybrid pipeline. Rejected *for now* because it makes the hybrid
  retrieval mechanism harder to reason about and explain; it's a strong
  candidate for a documented future optimization once the classic
  dense+BM25+RRF pipeline is well understood.
- **nomic-embed-text** (via Ollama): convenient since it's served the same
  way as the LLM, but BGE-large has stronger published retrieval benchmarks
  (MTEB) for English text.

## Why This Decision
Strong retrieval performance, well-documented, widely adopted in production
RAG systems, and keeping embeddings and sparse retrieval as two distinct,
individually-understandable components serves this project's learning goals.

## Consequences
- Two separate retrieval mechanisms (dense + sparse) to maintain instead of
  one unified model — more moving parts, but each is independently testable
  and explainable.
- Documented as a candidate future migration: swap to BGE-M3 and compare
  Recall@k once the evaluation framework (Phase 8) exists.
