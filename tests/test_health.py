"""Smoke tests for the health endpoint."""

from fastapi.testclient import TestClient


def test_health_returns_200(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_ok_body(client: TestClient) -> None:
    response = client.get("/health")
    assert response.json() == {"status": "ok"}


def test_health_returns_json_media_type(client: TestClient) -> None:
    response = client.get("/health")
    media_type = response.headers["content-type"].partition(";")[0].strip()
    assert media_type.lower() == "application/json"


def test_health_rejects_post(client: TestClient) -> None:
    response = client.post("/health")
    assert response.status_code == 405
