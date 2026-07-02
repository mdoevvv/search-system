# ADR-002: Vector Store — Qdrant

## Context
Need a store for dense embedding vectors supporting fast approximate nearest
neighbor (ANN) search, filtering, and self-hosted free deployment.

## Decision
Use **Qdrant**, self-hosted via Docker.

## Alternatives Considered
- **Chroma**: easiest to start with, popular in tutorials, but weaker
  filtering capabilities and a less production-representative story.
- **pgvector**: would let us avoid a second database entirely (reuse
  Postgres). Rejected as the *primary* vector store because we already need
  Postgres for relational metadata, and coupling ANN search into the same
  engine limits future scaling flexibility — but it's a legitimate simpler
  alternative worth naming in interviews as a considered tradeoff.
- **Weaviate**: comparable capability to Qdrant, heavier operational
  footprint for a solo project.

## Why This Decision
Qdrant has a mature HNSW implementation, native support for both dense and
sparse vectors (useful if we later migrate to BGE-M3-style unified hybrid),
solid filtering, and is widely used in production — all of which translate
to genuine engineering experience, not just a tutorial dependency.

## Consequences
- Adds a second stateful service to operate (beyond Postgres).
- Requires the two-database rationale to be well understood and articulated
  (see architecture.md §7).
