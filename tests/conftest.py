"""Shared pytest fixtures for the Grail test suite."""

import pytest
from fastapi.testclient import TestClient

from grail.interfaces.http.app import app


@pytest.fixture()
def client() -> TestClient:
    """Return a synchronous TestClient backed by the FastAPI application."""
    return TestClient(app)


@pytest.fixture
def anyio_backend() -> str:
    """Run ``@pytest.mark.anyio`` tests on asyncio only.

    anyio's pytest plugin would otherwise also parametrize on trio, which is not
    a dependency.  Pinning the backend keeps async tests deterministic and
    dependency-free.
    """
    return "asyncio"
