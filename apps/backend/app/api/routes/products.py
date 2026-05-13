from fastapi import APIRouter

from app.models.product import Product

router = APIRouter()


@router.get("/products")
def get_products():
    products = [
        Product(id=1, name="Laptop", price=55000),
        Product(id=2, name="Keyboard", price=2500),
        Product(id=3, name="Mouse", price=1200),
    ]

    return {"products": products}
