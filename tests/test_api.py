from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_empty_transcript_is_rejected():
    response = client.post("/api/analyze", json={"transcript": "   "})
    assert response.status_code == 422


def test_analyze_endpoint_returns_result():
    response = client.post(
        "/api/analyze",
        json={"transcript": "Please tell me your password."},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["risk_level"] == "High"
    assert data["id"] is not None


def test_oversized_transcript_is_rejected():
    response = client.post("/api/analyze", json={"transcript": "a" * 20001})
    assert response.status_code == 422
