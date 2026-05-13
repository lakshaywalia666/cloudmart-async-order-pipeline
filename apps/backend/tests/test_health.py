from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "cloudmart-backend"
    assert data["version"] == "0.1.0"
    assert data["environment"] == "local"
    assert data["database"]["status"] in ["not_configured", "ok", "error"]
    assert data["redis"]["status"] in ["not_configured", "ok", "error"]
