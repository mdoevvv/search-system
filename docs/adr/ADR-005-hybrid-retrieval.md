# ADR-005: Hybrid Retrieval — Dense (Qdrant) + Sparse (bm25s) + RRF

## Context
Pure dense retrieval misses exact keyword/entity matches (e.g., product
codes, names); pure sparse (BM25) misses semantic paraphrases. Production
RAG systems combine both.

## Decision
Retrieve top-k from Qdrant (dense) and top-k from a `bm25s` sparse index
independently, then combine via a hand-implemented **Reciprocal Rank Fusion
(RRF)**.

## Alternatives Considered
- **Qdrant native sparse vectors** (e.g., SPLADE-style learned sparse):
  keeps everything inside one system, but learned sparse vectors are less
  interpretable than classic BM25 and add another model to manage.
- **BGE-M3 unified retrieval**: see ADR-004 — deferred as a future
  optimization.
- **Using a library's built-in fusion** instead of implementing RRF
  ourselves: rejected because implementing it (it's ~10 lines) is
  significantly more valuable for understanding and interview defensibility
  than importing it.

## Why This Decision
Two independently-understandable retrieval mechanisms, combined via a
well-known, simple, tunable algorithm (RRF), gives the clearest path to
actually understanding *why* hybrid retrieval outperforms either method
alone — which we'll prove with real Recall@k/MRR numbers in Phase 8.

## Consequences
- Two indexes to keep in sync during ingestion (Qdrant + bm25s), rather than
  one.
- RRF's `k` constant is a tunable hyperparameter we'll need to evaluate
  empirically, not just default blindly.
