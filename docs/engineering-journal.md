# Engineering Journal

Living record of decisions, tradeoffs, debt, and talking points. Newest entries
at the top.

---

## 2026-07-03 — Phase 1, Milestone 1.4: Pre-commit + CI

**Completed:**
- `pyproject.toml`: Ruff lint/format config, mypy config (moderate strictness
  — `disallow_untyped_defs` + `check_untyped_defs`, not full `strict = true`)
- `.pre-commit-config.yaml`: generic hygiene hooks + Ruff + mypy
- `.github/workflows/ci.yml`: lint → format-check → mypy → pytest, on every
  push/PR to `main`
- Ran Ruff and mypy against the *existing* codebase and fixed what they
  found: an unused import, and unnecessary `# type: ignore` comments that
  turned out to be dead weight once `warn_unused_ignores` was enabled —
  replaced with proper `pytest.MonkeyPatch` / `pytest.CaptureFixture[str]`
  type hints instead of suppressing the check
- **Actually ran `pre-commit run --all-files` end-to-end** (not just
  validated YAML) and fixed two real bugs it surfaced:
  1. The mypy hook had `pass_filenames: false` but no target paths, so it
     had nothing to check — fixed by passing `app tests` explicitly
  2. The mypy hook runs in its own isolated environment; it only sees
     packages listed in `additional_dependencies`, which was missing
     `pytest` and `structlog` — fixed by adding them

**Key decisions:**
- Mypy strictness set to moderate, not full `strict = true` — full strict
  mode will fight hard against third-party libraries without complete type
  stubs that we'll add in later phases (`qdrant-client`, `bm25s`); better to
  hit that friction deliberately later than block this milestone on
  dependencies that don't exist yet
- Both pre-commit *and* CI configured (defense in depth) — pre-commit can be
  bypassed with `--no-verify`, so CI is the actual non-negotiable gate

**Technical debt incurred:** none — and two configuration bugs were caught
and fixed before being shipped, rather than after.

**Production checklist for this milestone:**
- ✅ All 7 tests still passing after cleanup
- ✅ Ruff, ruff-format, and mypy all clean across the whole codebase
- ✅ CI workflow present (not yet run on a real GitHub remote — that
  happens naturally once you push this to a repo)
- ⬜ Branch protection requiring CI to pass before merge — worth doing once
  this is on GitHub, noted as a follow-up, not blocking

**Next milestone:** 1.5 — the actual FastAPI app: healthcheck endpoint
proving Postgres/Qdrant/Redis/Ollama are all reachable. This is the last
milestone in Phase 1.

---

## 2026-07-03 — Phase 1, Milestone 1.3: Logging Setup

**Completed:**
- `app/core/logging.py`: `structlog` configured with env-aware rendering
  (colored console locally, JSON in production), integrated with stdlib
  `logging` so third-party libs (uvicorn, sqlalchemy) render consistently
- 4 tests written and passing — including a genuine check that production
  output is valid, parseable JSON with expected fields, and that log-level
  filtering actually suppresses DEBUG when level is set to INFO (not just
  "did it raise an exception")
- Verified full 7-test suite passes together; manually inspected local
  console output to confirm the design goal (structured fields, not
  sentences) actually holds

**Key decisions:**
- Deliberately did *not* add request-ID/job-ID context binding yet — those
  concepts don't exist in code yet (HTTP requests: Phase 7; ingestion jobs:
  Phase 2). Will add `structlog.contextvars.bind_contextvars()` calls at
  the point those entities are introduced, not preemptively.
- Third-party noisy loggers (`uvicorn.access`, `httpx`) pinned to WARNING by
  default to keep local dev output readable.

**Technical debt resolved:** the Milestone 1.2 gap (Docker Compose not
verified against a live daemon) is now closed — containers confirmed
healthy by direct verification.

**Technical debt incurred:** none.

**Production checklist for this milestone:**
- ✅ Tests (4, passing, verifying actual behavior not just "no crash")
- ✅ Type safety
- ✅ Documentation (module docstring explains usage contract)
- ⬜ Wired into an actual running app — no FastAPI app exists yet;
  happens in Milestone 1.5

**Next milestone:** 1.4 — Pre-commit (Ruff, mypy) + GitHub Actions CI skeleton

---

## 2026-07-03 — Phase 1, Milestone 1.2: Docker Compose Infrastructure

**Completed:**
- `docker/docker-compose.yml`: Qdrant, Postgres, Redis, Ollama, each with a
  container-level healthcheck and a named volume
- `Makefile` with `up`/`down`/`logs`/`ps`/`pull-model`/`test` targets
- README updated with local setup instructions

**Key decisions:**
- Distinguished container-level healthchecks (Docker/Compose readiness) from
  the application-level healthcheck endpoint coming in Milestone 1.5 — these
  answer different questions and both are needed
- Named volumes (not bind mounts) for all four services, so Docker manages
  data lifecycle independent of the host filesystem layout
- GPU passthrough for Ollama included but commented out — most contributors
  won't have an NVIDIA GPU locally; documented as an opt-in, not a default

**Technical debt incurred:**
- Compose file not yet verified against a live Docker daemon in this
  environment (sandbox has no Docker installed) — YAML structure validated,
  but the user should run `make up && make ps` locally to confirm health
  status before Milestone 1.5 depends on it. **This is a known gap, flagged
  explicitly rather than silently assumed working.**

**Production checklist for this milestone:**
- ✅ Configuration (env-driven credentials, matches `.env.example`)
- ✅ Documentation (README setup steps)
- ⬜ Tests — infra config isn't unit-testable in the traditional sense;
  will be indirectly verified by the Milestone 1.5 healthcheck endpoint
- N/A — logging, metrics (come in later milestones)

**Next milestone:** 1.3 — Logging setup

---

## 2026-07-03 — Phase 1, Milestone 1.1: Repo Scaffold + Configuration

**Completed:**
- Created full layered folder structure (`domain`, `application`,
  `infrastructure`, `api`, `evaluation`) as real packages with docstrings
  explaining each layer's responsibility
- Implemented `app/core/config.py` — typed `Settings` via `pydantic-settings`,
  cached accessor via `get_settings()`
- 3 tests written and passing (default loading, caching behavior, env
  override)
- `pyproject.toml`, `.env.example`, `.gitignore`

**Key decisions:**
- Config as a cached function (`lru_cache`) rather than a bare module-level
  singleton, specifically so tests can override env vars and get a fresh
  instance via `get_settings.cache_clear()`
- Ruff/mypy configuration deliberately deferred to Milestone 1.4 to keep this
  milestone scoped to config management only

**Technical debt incurred:** none — this is foundational scaffolding with
tests, not a shortcut.

**Production checklist for this milestone:**
- ✅ Validation (pydantic field validation)
- ✅ Type safety (full type hints)
- ✅ Tests (3, passing)
- ✅ Configuration (this *is* the config layer)
- ⬜ Logging — Milestone 1.3
- ⬜ CI enforcement — Milestone 1.4
- N/A — metrics, security review (nothing sensitive at this stage; `.env`
  is gitignored)

**Next milestone:** 1.2 — Docker Compose (Qdrant, Postgres, Redis, Ollama)

---

## 2026-07-03 — Phase 0: Foundations

**Completed:**
- Defined ports & adapters (clean architecture) as the organizing pattern
- Selected full tech stack (see ADRs 001–007)
- Wrote architecture.md and roadmap.md

**Key decisions:**
- Two-database architecture: Postgres for metadata/state, Qdrant for vectors —
  deliberate separation of concerns, not accidental complexity
- Hybrid retrieval built from two understandable components (BGE dense +
  `bm25s` sparse + hand-implemented RRF) rather than one black-box model
  (BGE-M3), prioritizing explainability during this learning phase
- OpenTelemetry deliberately deferred to Phase 9 to avoid instrumenting a
  pipeline that doesn't have enough stages yet to make tracing meaningful

**Technical debt incurred:** none yet — no code written.

**Open questions for later phases:**
- Chunking strategy choice (fixed vs. recursive vs. semantic) — deferred to
  Phase 2 where we'll compare them with actual data
- Whether Redis caching is worth the complexity at this project's scale —
  revisit in Phase 9

**Resume bullet points (draft — will sharpen as we build):**
- *"Designed and built a production-style hybrid RAG platform (dense + BM25 +
  RRF + cross-encoder reranking) using a ports-and-adapters architecture for
  full local-model swappability."*

**Interview talking points (draft):**
- Why two databases instead of one (Postgres + Qdrant) — separation of
  relational integrity concerns from ANN search concerns
- Why hybrid retrieval over dense-only — will back this with actual Recall@k
  numbers once Phase 8 eval framework exists

**Next milestone:** Phase 1 — project skeleton & infrastructure, pending
approval of Phase 0 plan.

---

## Template for future entries

```
## YYYY-MM-DD — Phase N: <name>

**Completed:**
-

**Key decisions:**
-

**Technical debt incurred:**
-

**Open questions:**
-

**Resume bullet points:**
-

**Interview talking points:**
-

**Next milestone:**
```
