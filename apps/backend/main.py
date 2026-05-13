from fastapi import FastAPI

app = FastAPI(
    title="CloudMart Backend API",
    description="Backend service for CloudMart Enterprise Platform",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "cloudmart-backend",
        "version": "0.1.0"
    }


@app.get("/products")
def get_products():
    return {
        "products": [
            {
                "id": 1,
                "name": "Laptop",
                "price": 55000
            },
            {
                "id": 2,
                "name": "Keyboard",
                "price": 2500
            },
            {
                "id": 3,
                "name": "Mouse",
                "price": 1200
            }
        ]
    }
