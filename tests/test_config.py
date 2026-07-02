"""Tests for application configuration loading.

These are the first tests in the project and deliberately establish the
pattern: config must be independently testable without any live
infrastructure (no Postgres, Qdrant, or Ollama required to run these).
"""

from app.core.config import Settings, get_settings


def test_settings_load_with_defaults() -> None:
    """Settings should load successfully using defaults when no .env is present."""
    settings = Settings(_env_file=None)  # type: ignore[call-arg]

    assert settings.environment == "local"
    assert settings.qdrant_url.startswith("http")
    assert settings.postgres_dsn.startswith("postgresql+asyncpg://")


def test_get_settings_is_cached() -> None:
    """get_settings() should return the same cached instance across calls."""
    get_settings.cache_clear()
    assert get_settings() is get_settings()


def test_settings_override_via_env(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    """Environment variables should override defaults."""
    monkeypatch.setenv("LLM_MODEL", "llama3.1:8b-instruct")
    settings = Settings(_env_file=None)  # type: ignore[call-arg]

    assert settings.llm_model == "llama3.1:8b-instruct"
