"""Minimal smoke test for the health endpoint."""

from fastapi.testclient import TestClient

from grail.interfaces.http.app import app

client = TestClient(app)


def test_health_returns_200() -> None:
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_ok_body() -> None:
    response = client.get("/health")
    assert response.json() == {"status": "ok"}
