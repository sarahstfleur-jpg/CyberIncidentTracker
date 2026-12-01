import pytest
from fastapi.testclient import TestClient

from backend.main import app
from backend import database


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "test_incidents.db"
    )

    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def sample_incident():
    return {
        "title": "Test phishing incident",
        "description": "Suspicious email detected.",
        "category": "Phishing",
        "severity": "High"
    }


def test_health(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_empty_database(client):
    response = client.get("/api/incidents")

    assert response.status_code == 200
    assert response.json() == []


def test_create_incident(client, sample_incident):
    response = client.post(
        "/api/incidents",
        json=sample_incident
    )

    assert response.status_code == 201
    assert response.json()["id"] == 1


def test_list_incidents(client, sample_incident):
    client.post("/api/incidents", json=sample_incident)

    response = client.get("/api/incidents")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == sample_incident["title"]


def test_get_incident(client, sample_incident):
    client.post("/api/incidents", json=sample_incident)

    response = client.get("/api/incidents/1")

    assert response.status_code == 200
    assert response.json()["severity"] == "High"
    assert response.json()["status"] == "Open"


def test_update_incident(client, sample_incident):
    client.post("/api/incidents", json=sample_incident)

    response = client.patch(
        "/api/incidents/1",
        json={"status": "Resolved"}
    )

    assert response.status_code == 200

    incident = client.get("/api/incidents/1").json()

    assert incident["status"] == "Resolved"


def test_invalid_severity(client, sample_incident):
    sample_incident["severity"] = "Invalid"

    response = client.post(
        "/api/incidents",
        json=sample_incident
    )

    assert response.status_code == 422
    assert client.get("/api/incidents").json() == []


def test_invalid_status(client, sample_incident):
    client.post("/api/incidents", json=sample_incident)

    response = client.patch(
        "/api/incidents/1",
        json={"status": "Invalid"}
    )

    assert response.status_code == 422


def test_missing_incident(client):
    response = client.get("/api/incidents/999")

    assert response.status_code == 404


def test_update_missing_incident(client):
    response = client.patch(
        "/api/incidents/999",
        json={"status": "Resolved"}
    )

    assert response.status_code == 404


def test_sql_injection_input(client, sample_incident):
    malicious_title = "'; DROP TABLE incidents; --"

    sample_incident["title"] = malicious_title

    response = client.post(
        "/api/incidents",
        json=sample_incident
    )

    assert response.status_code == 201

    response = client.get("/api/incidents")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == malicious_title


def test_missing_required_field(client, sample_incident):
    del sample_incident["title"]

    response = client.post(
        "/api/incidents",
        json=sample_incident
    )

    assert response.status_code == 422
