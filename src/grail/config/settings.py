"""Typed application settings loaded from the environment.

Configuration is read from environment variables and optionally from a ``.env``
file in the working directory.  Every variable uses the ``GRAIL_`` prefix so
that Grail's configuration does not clash with other processes in the same
environment.

Calling :func:`get_settings` returns a cached :class:`Settings` instance.
Validation runs on first call; pydantic-settings raises ``ValidationError``
immediately if a required value is missing or has the wrong type.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application-wide configuration validated on startup.

    All fields are read from environment variables whose names are the
    field names in upper-case with the ``GRAIL_`` prefix applied
    (e.g. ``GRAIL_APP_NAME``, ``GRAIL_ENVIRONMENT``).

    Attributes:
        app_name:       Human-readable application name shown in API docs.
        environment:    Deployment environment.  Controls behaviour such as
                        debug output and strict validation.
        log_level:      Minimum log level emitted by the application
                        (DEBUG / INFO / WARNING / ERROR / CRITICAL).
        database_url:   SQLAlchemy-compatible database connection URL.
                        Required once persistence is introduced; ``None``
                        is accepted during early development before the
                        database layer exists.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="GRAIL_",
        env_ignore_empty=False,
        extra="ignore",
        frozen=True,
    )

    app_name: str = "Grail"
    environment: Literal["development", "staging", "production"] = "development"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"

    # Placeholder — database configuration is out of scope for M0.
    # Set to a valid PostgreSQL URL before enabling persistence.
    database_url: str | None = None


@lru_cache
def get_settings() -> Settings:
    """Return the application settings, loading and validating on first call.

    The result is cached for the lifetime of the process.  Call
    ``get_settings.cache_clear()`` in tests to reset between cases.
    """
    return Settings()
