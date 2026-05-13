from fastapi import APIRouter, HTTPException

from app.core.cache import enqueue_order_job
from app.core.config import settings
from app.core.database import get_database_connection
from app.models.order import OrderCreate

router = APIRouter()


@router.post("/orders")
def create_order(order: OrderCreate):
    if not settings.DATABASE_URL:
        raise HTTPException(status_code=503, detail="Database is not configured")

    try:
        with get_database_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO orders (product_id, quantity, status)
                    VALUES (%s, %s, %s)
                    RETURNING id, product_id, quantity, status, created_at;
                    """,
                    (order.product_id, order.quantity, "pending"),
                )

                created_order = cursor.fetchone()

            connection.commit()

        queue_result = enqueue_order_job(created_order)

        return {
            "message": "Order created successfully",
            "order": created_order,
            "queue": queue_result,
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/orders")
def get_orders():
    if not settings.DATABASE_URL:
        raise HTTPException(status_code=503, detail="Database is not configured")

    try:
        with get_database_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, product_id, quantity, status, created_at
                    FROM orders
                    ORDER BY id DESC;
                    """
                )

                orders = cursor.fetchall()

        return {
            "orders": orders
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
