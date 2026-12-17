"""Shared pytest fixtures for the Grail test suite."""

import pytest
from fastapi.testclient import TestClient

from grail.interfaces.http.app import app


@pytest.fixture()
def client() -> TestClient:
    """Return a synchronous TestClient backed by the FastAPI application."""
    return TestClient(app)
