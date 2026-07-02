"""Tests for structured logging configuration.

Verifies logging actually configures without error in both local and
production-like modes, and that production mode genuinely emits
machine-parseable JSON — not just that no exception was raised.
"""

import json

import pytest

from app.core.config import Settings
from app.core.logging import configure_logging, get_logger


def test_configure_logging_local_mode_does_not_raise() -> None:
    settings = Settings(_env_file=None, environment="local")
    configure_logging(settings)


def test_configure_logging_production_mode_does_not_raise() -> None:
    settings = Settings(_env_file=None, environment="production")
    configure_logging(settings)


def test_production_logs_are_valid_json(capsys: pytest.CaptureFixture[str]) -> None:
    """In production mode, a log line must be parseable as JSON with expected fields."""
    settings = Settings(_env_file=None, environment="production", log_level="INFO")
    configure_logging(settings)

    log = get_logger("test.logger")
    log.info("ingestion_job_started", job_id="abc123", document_count=5)

    captured = capsys.readouterr()
    line = captured.out.strip().splitlines()[-1]
    payload = json.loads(line)

    assert payload["event"] == "ingestion_job_started"
    assert payload["job_id"] == "abc123"
    assert payload["document_count"] == 5
    assert payload["level"] == "info"


def test_log_level_filters_debug_when_set_to_info(capsys: pytest.CaptureFixture[str]) -> None:
    """DEBUG-level logs should be suppressed when log_level is INFO."""
    settings = Settings(_env_file=None, environment="production", log_level="INFO")
    configure_logging(settings)

    log = get_logger("test.logger")
    log.debug("this_should_be_filtered_out")
    log.info("this_should_appear")

    captured = capsys.readouterr()
    assert "this_should_be_filtered_out" not in captured.out
    assert "this_should_appear" in captured.out
