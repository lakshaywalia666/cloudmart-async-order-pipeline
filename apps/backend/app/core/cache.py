import redis

from app.core.config import settings


def check_redis_connection():
    if not settings.REDIS_URL:
        return {
            "status": "not_configured"
        }

    try:
        redis_client = redis.from_url(
            settings.REDIS_URL,
            socket_connect_timeout=3,
            socket_timeout=3,
            decode_responses=True,
        )

        redis_client.ping()

        return {
            "status": "ok"
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
