# ADR-001: Ports & Adapters (Clean) Architecture

## Context
RAG systems have many swappable external dependencies (LLM, embedding model,
vector store, sparse index). Coupling business logic directly to vendor SDKs
makes the system hard to test and hard to evolve as better local models and
tools emerge.

## Decision
Use a layered architecture: domain (entities + port interfaces), application
(use cases), infrastructure (concrete adapters), interface (FastAPI). All
dependencies point inward toward the domain.

## Alternatives Considered
- **Flat script architecture** (single `main.py` calling SDKs directly):
  fastest to write initially, but untestable without live infra and painful
  to extend past a demo.
- **Framework-driven structure** (e.g., organizing purely around LangChain
  abstractions): couples the project's architecture to a specific framework's
  opinions rather than our own domain model; also weaker interview story
  ("I used LangChain" vs. "I designed the interfaces").

## Why This Decision
Testability, swappability, and — pragmatically — this is closer to how
production AI teams structure retrieval services, which matters for both
learning value and interview credibility.

## Consequences
- More upfront files/interfaces than a script would need.
- Every new external tool integration requires writing a port + adapter,
  which is slightly more work than calling the SDK directly, in exchange for
  isolation and testability.
