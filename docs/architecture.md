# Architecture

Status: **Phase 0 — Foundations**
Last updated: 2026-07-03

## 1. System Overview

This is a production-oriented Retrieval-Augmented Generation (RAG) platform built
around a **hybrid retrieval pipeline** (dense + sparse + reranking) and served over
a FastAPI HTTP API. All inference runs locally — no paid third-party APIs.

The system is split into three pipelines:

1. **Ingestion**: raw documents → parsed text → chunks → embeddings → indexed storage
2. **Retrieval**: user query → dense search + sparse search → fusion → rerank → context
3. **Generation**: retrieved context + query → grounded, cited LLM answer

## 2. Architectural Style: Ports & Adapters (Clean Architecture)

We use a layered architecture where dependencies point **inward**, toward the domain:

```
┌─────────────────────────────────────────────┐
│  Interface Layer (FastAPI routers, schemas)  │
├─────────────────────────────────────────────┤
│  Application Layer (use cases / services)    │
├─────────────────────────────────────────────┤
│  Domain Layer (entities, ports/interfaces)   │
├─────────────────────────────────────────────┤
│  Infrastructure Layer (Qdrant, Ollama,       │
│  Postgres, Redis, bm25s — concrete adapters) │
└─────────────────────────────────────────────┘
```

**Why:** Business logic (chunking rules, retrieval strategy, fusion, grounding
rules) never imports a vendor SDK directly. It depends on an interface
(a "port"). Infrastructure code implements that interface (an "adapter").

**Consequence:** any external tool (Qdrant, Ollama, the embedding model) can be
swapped by writing a new adapter class, with zero changes to application logic.
This is what makes the system testable without live infrastructure, and it's a
legitimate production concern, not just resume-padding — teams change vector DBs
and model providers more often than beginners expect.

See `docs/adr/ADR-001-clean-architecture.md` for the full decision record.

## 3. Core Domain Ports

These are the abstract interfaces the application layer depends on. Concrete
implementations live in `infrastructure/`.

| Port | Responsibility | Phase implemented |
|---|---|---|
| `DocumentRepositoryPort` | CRUD + dedup for document/chunk metadata (Postgres) | Phase 2 |
| `EmbeddingPort` | Text → dense vector | Phase 3 |
| `VectorStorePort` | Store/query dense vectors (Qdrant) | Phase 3 |
| `SparseIndexPort` | Store/query BM25 sparse index (bm25s) | Phase 4 |
| `RerankerPort` | Re-score (query, chunk) pairs | Phase 5 |
| `LLMPort` | Prompt → generated text (Ollama) | Phase 6 |
| `CachePort` | Get/set cached query results (Redis) | Phase 9 |
| `TaskQueuePort` | Enqueue async ingestion jobs (arq) | Phase 2 |

## 4. Folder Structure (target — built incrementally by phase)

```
rag-platform/
├── app/
│   ├── api/                # FastAPI routers, request/response schemas
│   ├── core/                # config (pydantic-settings), logging, DI wiring
│   ├── domain/
│   │   ├── entities/         # Document, Chunk, Query, RetrievalResult
│   │   └── ports/             # abstract interfaces listed above
│   ├── application/
│   │   ├── ingestion/         # use cases: IngestDocument, ReindexDocument
│   │   ├── retrieval/          # use cases: HybridRetrieve, Rerank
│   │   └── generation/         # use cases: GenerateGroundedAnswer
│   ├── infrastructure/
│   │   ├── llm/                # OllamaLLMAdapter
│   │   ├── embeddings/          # BGEEmbeddingAdapter
│   │   ├── vectorstore/          # QdrantAdapter
│   │   ├── sparse/                # BM25Adapter (bm25s)
│   │   ├── db/                     # SQLAlchemy models, repositories, Alembic
│   │   ├── cache/                   # RedisCacheAdapter
│   │   └── queue/                    # arq task definitions
│   └── evaluation/              # golden dataset, metrics, eval harness
├── tests/
├── docs/
│   ├── architecture.md
│   ├── roadmap.md
│   ├── engineering-journal.md
│   ├── session-handoff.md
│   └── adr/
├── docker/
│   └── docker-compose.yml
├── scripts/
├── pyproject.toml
└── README.md
```

## 5. Data Flow — Ingestion Pipeline

```mermaid
flowchart LR
    A[Upload Document] --> B[Parse: PDF/MD/HTML]
    B --> C[Chunking Strategy]
    C --> D[Postgres: register chunks]
    C --> E[Embed chunks - BGE]
    E --> F[Qdrant: index dense vectors]
    C --> G[bm25s: index sparse]
    D --> H[Job marked complete]
```

Ingestion is asynchronous (via `arq`) so uploading a large document doesn't
block the API thread.

## 6. Data Flow — Query Pipeline

```mermaid
flowchart LR
    Q[User Query] --> R1[Dense Search - Qdrant]
    Q --> R2[Sparse Search - bm25s]
    R1 --> F[Reciprocal Rank Fusion]
    R2 --> F
    F --> RR[Cross-Encoder Rerank]
    RR --> CTX[Assemble Context + Citations]
    CTX --> LLM[Ollama: Grounded Generation]
    LLM --> ANS[Answer with Citations]
```

## 7. Two-Database Rationale (brief)

Postgres and Qdrant serve different jobs on purpose:

- **Postgres**: source of truth for *documents and their state* — versions,
  ingestion status, dedup hashes, evaluation results. Needs transactions and
  relational integrity.
- **Qdrant**: purpose-built for approximate nearest-neighbor search at scale.
  Not designed for relational queries or transactional metadata.

Full reasoning in `ADR-007-relational-database.md`.

## 8. What's Deliberately Deferred

- OpenTelemetry tracing → Phase 9 (premature before there are multiple stages
  worth tracing)
- Authentication/rate limiting → Phase 7
- Horizontal scaling / multi-node Qdrant → noted as future work, out of scope
  for this project's size
