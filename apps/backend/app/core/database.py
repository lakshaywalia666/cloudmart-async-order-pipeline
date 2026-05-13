import psycopg
from psycopg.rows import dict_row

from app.core.config import settings


def get_database_connection():
    return psycopg.connect(
        settings.DATABASE_URL,
        connect_timeout=3,
        row_factory=dict_row,
    )


def check_database_connection():
    if not settings.DATABASE_URL:
        return {
            "status": "not_configured"
        }

    try:
        with get_database_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()

        return {
            "status": "ok"
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }


def init_database():
    if not settings.DATABASE_URL:
        return

    with get_database_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS orders (
                    id SERIAL PRIMARY KEY,
                    product_id INTEGER NOT NULL,
                    quantity INTEGER NOT NULL,
                    status TEXT NOT NULL DEFAULT 'pending',
                    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
                );
                """
            )

        connection.commit()
