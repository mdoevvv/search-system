# RAG Platform

A production-style Retrieval-Augmented Generation platform built with hybrid
retrieval (dense + BM25 + Reciprocal Rank Fusion), cross-encoder reranking,
and grounded, cited generation — running entirely on free, local models.

**Status:** Phase 0 — Architecture & Planning ([roadmap](docs/roadmap.md))

## Stack

- **API:** FastAPI + Pydantic v2
- **LLM:** Ollama (Qwen2.5-7B-Instruct)
- **Embeddings:** BAAI/bge-large-en-v1.5
- **Vector store:** Qdrant
- **Sparse retrieval:** bm25s
- **Metadata store:** PostgreSQL
- **Task queue:** arq + Redis
- **Tooling:** uv, Ruff, mypy, pytest, GitHub Actions

Full architecture and decision rationale: [`docs/architecture.md`](docs/architecture.md),
[`docs/adr/`](docs/adr/).

## Setup

Requires Docker and Python 3.12+.

```bash
# Start Qdrant, Postgres, Redis, Ollama
make up

# Check that all services are healthy (may take ~20s on first start)
make ps

# Pull the default local LLM model
make pull-model

# Install Python dependencies
pip install -e ".[dev]"    # or: uv sync

# Copy env file
cp .env.example .env

# Run tests
make test
```

Tear down with `make down`. See [`docs/roadmap.md`](docs/roadmap.md) for
what's implemented so far, and [`docs/CHANGELOG.md`](docs/CHANGELOG.md) for
exactly what changed in each delivered update. There's no application code
exposed over HTTP yet; that starts with the healthcheck endpoint in
Milestone 1.5.

## License

TBD
