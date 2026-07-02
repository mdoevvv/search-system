# ADR-007: Relational Database — PostgreSQL

## Context
Need to track document/chunk metadata, ingestion job state, dedup hashes,
and evaluation results — all relational, transactional concerns that a
vector database is not designed to handle well.

## Decision
Use **PostgreSQL** as the system of record for all non-vector state,
accessed via SQLAlchemy + Alembic migrations.

## Alternatives Considered
- **SQLite**: zero-config, fine for a single-user prototype, but doesn't
  reflect how production systems handle concurrent writes (e.g., multiple
  ingestion workers writing job status simultaneously) and isn't a
  realistic production choice at any real scale.
- **MongoDB**: document metadata is naturally somewhat schema-flexible, but
  the relationships we actually need (documents → chunks → evaluation runs)
  are relational, and we'd lose transactional guarantees for no real benefit.
- **Storing everything in Qdrant payloads**: rejected — Qdrant payloads are
  not designed for complex relational queries, joins, or transactional
  updates; this would silently reintroduce a "one database doing two jobs
  badly" problem.

## Why This Decision
Postgres gives us real ACID transactions for ingestion job state (critical
once jobs run concurrently via `arq` workers), mature migration tooling
(Alembic), and is the most defensible, realistic choice for a system meant
to resemble production software.

## Consequences
- Two stateful services to run (Postgres + Qdrant) instead of one — this is
  the deliberate two-database architecture documented in architecture.md §7.
- Chunk metadata (document ID, position, hash) lives in Postgres while the
  actual vector lives in Qdrant, linked by a shared chunk ID — this
  cross-database consistency is a real engineering concern we'll need to
  handle carefully during ingestion (Phase 2).
