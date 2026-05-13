from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_products():
    response = client.get("/products")

    assert response.status_code == 200

    data = response.json()
    assert "products" in data
    assert len(data["products"]) == 3

    first_product = data["products"][0]
    assert first_product["id"] == 1
    assert first_product["name"] == "Laptop"
    assert first_product["price"] == 55000
