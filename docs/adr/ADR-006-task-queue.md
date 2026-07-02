# ADR-006: Async Task Queue — arq + Redis

## Context
Document ingestion (parse → chunk → embed → index) is slow relative to an
HTTP request and shouldn't block the API thread or time out a client
connection.

## Decision
Use **arq** (async Redis-backed job queue) for background ingestion jobs.

## Alternatives Considered
- **Celery + Redis/RabbitMQ**: the industry-standard choice and a reasonable
  one, but its API and configuration surface is built for much larger,
  multi-queue, multi-worker-type systems. Heavier than this project needs.
- **FastAPI `BackgroundTasks`**: simplest option, no extra infrastructure —
  but runs in-process, doesn't survive a server restart, and doesn't scale to
  multiple workers. Rejected because ingestion jobs are exactly the kind of
  durable, potentially-long-running work that benefits from a real queue.

## Why This Decision
`arq` is async-native (matches FastAPI's async request handling directly,
no sync/async bridging), lightweight, and Redis is a dependency we want
anyway for caching (see roadmap Phase 9) — so it's not an extra service, just
an extra use of one we already have.

## Consequences
- Ingestion job state must be tracked explicitly in Postgres (job status:
  pending/processing/complete/failed) since arq itself doesn't give us a
  long-term audit trail.
- Requires running a separate `arq` worker process alongside the API server.
