# Roadmap

Status legend: ✅ Complete · 🔄 In Progress · ⬜ Not Started

## Phase 0 — Foundations & Planning ✅
**Goal:** Design the system before writing code.
- ✅ Define architecture (ports & adapters)
- ✅ Select and justify tech stack
- ✅ Create roadmap, journal, ADRs
- ✅ Get approval to proceed to Phase 1

## Phase 1 — Project Skeleton & Infrastructure 🔄
**Goal:** A running, empty skeleton with all infra containers healthy.
- ✅ Repo scaffold (`pyproject.toml`, layered folder structure)
- ✅ Config management (`pydantic-settings`, `.env`) — 3 tests passing
- ✅ `docker-compose.yml`: Qdrant, Postgres, Redis, Ollama (+ Makefile)
- ✅ Logging setup (`structlog`, env-aware JSON/console rendering) — 4 tests passing
- ✅ Pre-commit (Ruff, mypy) + GitHub Actions CI skeleton — verified end-to-end
- ⬜ Healthcheck endpoint proving all services are reachable

## Phase 2 — Document Ingestion Pipeline ⬜
**Goal:** Upload a document → it's parsed, chunked, and tracked in Postgres.
- Parsers: PDF, Markdown, HTML, plain text
- Chunking strategies (fixed-size, recursive, semantic) — comparative discussion
- Document/chunk schema + Alembic migrations
- Dedup via content hashing
- Async ingestion job via `arq`

## Phase 3 — Embeddings & Vector Indexing ⬜
**Goal:** Chunks become searchable dense vectors.
- BGE embedding adapter (batched, local)
- Qdrant collection schema design
- Indexing pipeline wired into ingestion
- Basic dense-only retrieval endpoint (for testing before hybrid)

## Phase 4 — Sparse Retrieval & Hybrid Fusion ⬜
**Goal:** Add BM25 and combine with dense via RRF.
- `bm25s` index build + persistence
- Reciprocal Rank Fusion implementation
- Hybrid retriever use case
- First retrieval quality comparison: dense-only vs. hybrid

## Phase 5 — Reranking & Context Assembly ⬜
**Goal:** Precision pass before generation.
- Cross-encoder reranker integration
- Context window assembly with citation tracking (which chunk → which source)
- Token budget management

## Phase 6 — Grounded Generation ⬜
**Goal:** Answers that cite sources and refuse to hallucinate ungrounded claims.
- Ollama LLM adapter
- Grounded prompt design + citation enforcement
- Streaming responses
- Basic hallucination mitigation techniques

## Phase 7 — Public API Layer ⬜
**Goal:** A real HTTP interface a client could use.
- FastAPI routers (ingest, query, document management)
- Request/response schemas, validation, error handling
- API key auth, basic rate limiting

## Phase 8 — Evaluation Framework ⬜
**Goal:** Prove the system works, with numbers.
- Golden Q&A dataset construction
- Retrieval metrics: Recall@k, MRR
- Faithfulness/groundedness eval (local LLM-as-judge)
- Automated regression eval pipeline

## Phase 9 — Observability & Hardening ⬜
**Goal:** Production-readiness pass.
- Structured logging → OpenTelemetry tracing across pipeline stages
- Redis query caching
- Security review (input validation, prompt injection considerations)

## Phase 10 — CI/CD & Deployment ⬜
**Goal:** Ship it.
- Full GitHub Actions pipeline (lint, type-check, test, build image)
- Deployment documentation
- Basic load testing

## Phase 11 — Portfolio Packaging ⬜
**Goal:** Make the work legible to a recruiter/interviewer.
- README with architecture diagrams + eval results
- Demo script/recording
- Resume bullet points
- Interview talking points doc

---
*Milestones within each phase will be broken down in detail (folder structure,
interfaces, ADRs, study topics, interview questions) at the start of that
phase — not all upfront, to keep planning grounded in what we actually know
once we get there.*
