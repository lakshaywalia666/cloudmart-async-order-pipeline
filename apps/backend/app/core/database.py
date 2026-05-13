import psycopg

from app.core.config import settings


def check_database_connection():
    if not settings.DATABASE_URL:
        return {
            "status": "not_configured"
        }

    try:
        with psycopg.connect(settings.DATABASE_URL, connect_timeout=3) as connection:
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
