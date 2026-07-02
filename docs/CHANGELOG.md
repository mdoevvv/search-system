# Changelog

Tracks exactly what changed in each delivered zip, so you can copy-paste
over your local folder without losing track of what's new. Newest entries
at the top, matching `engineering-journal.md`.

**How to use this:** if you've made local edits to a file listed under
"Modified" below before pulling a new zip, check that file for conflicts
before overwriting — everything else is safe to blindly copy over.

---

## 2026-07-03 — Phase 1, Milestone 1.4: Pre-commit + CI

**Added**
- `.pre-commit-config.yaml`
- `.github/workflows/ci.yml`

**Modified**
- `pyproject.toml` — added Ruff/mypy dev dependencies and tool config
- `tests/test_config.py` — removed unnecessary `type: ignore` comments, added proper `pytest.MonkeyPatch` type hint
- `tests/test_logging.py` — removed unused `import logging`, removed unnecessary `type: ignore` comments, added proper `pytest.CaptureFixture[str]` type hints
- `docs/roadmap.md` — Phase 1 fully checked off except Milestone 1.5
- `docs/engineering-journal.md` — new entry

**Removed**
- none

---

## 2026-07-03 — Process: Added this changelog

**Added**
- `docs/CHANGELOG.md` (this file)

No code changes. Going forward, every milestone response updates this file.

---

## 2026-07-03 — Phase 1, Milestone 1.3: Logging Setup

**Added**
- `app/core/logging.py`
- `tests/test_logging.py`

**Modified**
- `pyproject.toml` — added `structlog` dependency
- `docs/roadmap.md` — checked off logging milestone
- `docs/engineering-journal.md` — new entry

**Removed**
- none

---

## 2026-07-03 — Phase 1, Milestone 1.2: Docker Compose Infrastructure

**Added**
- `docker/docker-compose.yml`
- `Makefile`

**Modified**
- `README.md` — added local setup instructions
- `docs/roadmap.md` — checked off docker-compose milestone
- `docs/engineering-journal.md` — new entry

**Removed**
- none

---

## 2026-07-03 — Phase 1, Milestone 1.1: Repo Scaffold + Configuration

**Added**
- `app/__init__.py` and full layered package scaffold (all with docstrings):
  `app/core/`, `app/domain/` (+ `entities/`, `ports/`), `app/application/`
  (+ `ingestion/`, `retrieval/`, `generation/`), `app/infrastructure/`
  (+ `llm/`, `embeddings/`, `vectorstore/`, `sparse/`, `db/`, `cache/`,
  `queue/`), `app/api/`, `app/evaluation/`
- `app/core/config.py` — typed `Settings` via pydantic-settings
- `tests/__init__.py`, `tests/test_config.py`
- `pyproject.toml`
- `.env.example`
- `.gitignore`

**Modified**
- `docs/roadmap.md` — Phase 0 marked complete, Phase 1 milestone checked off
- `docs/engineering-journal.md` — new entry

**Removed**
- none

---

## 2026-07-03 — Phase 0: Foundations & Planning

**Added**
- `README.md`
- `docs/architecture.md`
- `docs/roadmap.md`
- `docs/engineering-journal.md`
- `docs/adr/ADR-001-clean-architecture.md`
- `docs/adr/ADR-002-vector-store.md`
- `docs/adr/ADR-003-llm-inference.md`
- `docs/adr/ADR-004-embedding-model.md`
- `docs/adr/ADR-005-hybrid-retrieval.md`
- `docs/adr/ADR-006-task-queue.md`
- `docs/adr/ADR-007-relational-database.md`

**Modified**
- none (first delivery)

**Removed**
- none
