"""Centralized, validated application configuration.

Every piece of runtime configuration (database URLs, model names, ports)
is defined here as a typed field on `Settings`. Nothing else in the
codebase should read `os.environ` directly — this is the single source
of truth, and it fails fast at startup if something is misconfigured,
rather than failing deep inside a request handler later.

See docs/adr/ADR-001-clean-architecture.md for why config lives in
`core/` rather than scattered across infrastructure adapters.
"""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed application settings, loaded from environment variables / .env."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # --- App ---
    environment: str = Field(
        default="local",
        description="Deployment environment: local | ci | production",
    )
    log_level: str = Field(default="INFO")

    # --- Postgres (metadata store — documents, chunks, ingestion jobs) ---
    postgres_dsn: str = Field(
        default="postgresql+asyncpg://rag:rag@localhost:5432/rag",
        description="Async SQLAlchemy DSN for the metadata store.",
    )

    # --- Qdrant (dense vector store) ---
    qdrant_url: str = Field(default="http://localhost:6333")

    # --- Redis (task queue broker + cache) ---
    redis_url: str = Field(default="redis://localhost:6379/0")

    # --- Ollama (local LLM inference) ---
    ollama_base_url: str = Field(default="http://localhost:11434")
    llm_model: str = Field(default="qwen2.5:7b-instruct")

    # --- Embeddings ---
    embedding_model: str = Field(default="BAAI/bge-large-en-v1.5")


@lru_cache
def get_settings() -> Settings:
    """Return a cached `Settings` instance.

    Using `lru_cache` instead of a bare module-level singleton means
    tests can clear the cache (`get_settings.cache_clear()`) and get a
    fresh instance after monkeypatching environment variables, without
    needing to reload the module.
    """
    return Settings()
