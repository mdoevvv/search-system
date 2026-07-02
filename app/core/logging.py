"""Structured logging configuration.

Uses structlog for structured, leveled logging: human-readable colored
output locally, JSON output anywhere production-like (so it's ingestible
by log aggregation tools such as Datadog or CloudWatch).

Call `configure_logging()` once at process startup, before any other
module logs anything (this happens in the FastAPI app's startup, added
in Milestone 1.5). Everywhere else in the codebase, get a logger via
`get_logger(__name__)` — never configure logging ad hoc in individual
modules.
"""

import logging
import sys

import structlog

from app.core.config import Settings

# Processors shared between structlog-originated logs and logs coming from
# stdlib logging (e.g. uvicorn, sqlalchemy) — this is what keeps output
# consistent regardless of which library emitted the log line.
_SHARED_PROCESSORS: list[structlog.types.Processor] = [
    structlog.contextvars.merge_contextvars,
    structlog.stdlib.add_log_level,
    structlog.stdlib.add_logger_name,
    structlog.processors.TimeStamper(fmt="iso"),
    structlog.processors.StackInfoRenderer(),
    structlog.processors.format_exc_info,
]


def configure_logging(settings: Settings) -> None:
    """Configure structlog + stdlib logging for the whole process.

    `environment == "local"` gets a colored, human-readable console
    renderer. Anything else gets JSON.
    """
    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    is_local = settings.environment == "local"

    renderer: structlog.types.Processor = (
        structlog.dev.ConsoleRenderer() if is_local else structlog.processors.JSONRenderer()
    )

    structlog.configure(
        processors=[
            *_SHARED_PROCESSORS,
            structlog.stdlib.ProcessorFormatter.wrap_for_formatter,
        ],
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.make_filtering_bound_logger(level),
        cache_logger_on_first_use=True,
    )

    formatter = structlog.stdlib.ProcessorFormatter(
        foreign_pre_chain=_SHARED_PROCESSORS,
        processors=[
            structlog.stdlib.ProcessorFormatter.remove_processors_meta,
            renderer,
        ],
    )

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.handlers = [handler]
    root_logger.setLevel(level)

    # Quiet noisy third-party loggers unless someone is debugging them specifically.
    for noisy_logger in ("uvicorn.access", "httpx"):
        logging.getLogger(noisy_logger).setLevel(logging.WARNING)


def get_logger(name: str) -> structlog.stdlib.BoundLogger:
    """Return a structured logger bound to `name` (conventionally `__name__`)."""
    return structlog.get_logger(name)
