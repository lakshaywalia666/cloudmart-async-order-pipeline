from fastapi.testclient import TestClient

from app.api.routes import orders as orders_route
from app.main import app

client = TestClient(app)


class FakeSettings:
    def __init__(self, database_url):
        self.DATABASE_URL = database_url


class FakeCursor:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def execute(self, query, params=None):
        self.query = query
        self.params = params

    def fetchone(self):
        return {
            "id": 1,
            "product_id": 1,
            "quantity": 2,
            "status": "pending",
            "created_at": "2026-05-13T00:00:00",
        }

    def fetchall(self):
        return [
            {
                "id": 1,
                "product_id": 1,
                "quantity": 2,
                "status": "processed",
                "created_at": "2026-05-13T00:00:00",
            }
        ]


class FakeConnection:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def cursor(self):
        return FakeCursor()

    def commit(self):
        self.committed = True


def fake_get_database_connection():
    return FakeConnection()


def fake_enqueue_order_job(order):
    return {
        "status": "queued",
        "order_id": order["id"],
    }


def test_create_order_returns_503_when_database_not_configured(monkeypatch):
    monkeypatch.setattr(
        orders_route,
        "settings",
        FakeSettings(database_url=None),
    )

    response = client.post(
        "/orders",
        json={
            "product_id": 1,
            "quantity": 2,
        },
    )

    assert response.status_code == 503
    assert response.json()["detail"] == "Database is not configured"


def test_create_order_success(monkeypatch):
    monkeypatch.setattr(
        orders_route,
        "settings",
        FakeSettings(database_url="postgresql://test"),
    )
    monkeypatch.setattr(
        orders_route,
        "get_database_connection",
        fake_get_database_connection,
    )
    monkeypatch.setattr(
        orders_route,
        "enqueue_order_job",
        fake_enqueue_order_job,
    )

    response = client.post(
        "/orders",
        json={
            "product_id": 1,
            "quantity": 2,
        },
    )

    assert response.status_code == 200

    data = response.json()
    assert data["message"] == "Order created successfully"
    assert data["order"]["id"] == 1
    assert data["order"]["product_id"] == 1
    assert data["order"]["quantity"] == 2
    assert data["order"]["status"] == "pending"
    assert data["queue"]["status"] == "queued"
    assert data["queue"]["order_id"] == 1


def test_get_orders_success(monkeypatch):
    monkeypatch.setattr(
        orders_route,
        "settings",
        FakeSettings(database_url="postgresql://test"),
    )
    monkeypatch.setattr(
        orders_route,
        "get_database_connection",
        fake_get_database_connection,
    )

    response = client.get("/orders")

    assert response.status_code == 200

    data = response.json()
    assert "orders" in data
    assert len(data["orders"]) == 1
    assert data["orders"][0]["id"] == 1
    assert data["orders"][0]["status"] == "processed"