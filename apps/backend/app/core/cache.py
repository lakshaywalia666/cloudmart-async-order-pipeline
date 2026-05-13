import json

import redis

from app.core.config import settings


def get_redis_client():
    return redis.from_url(
        settings.REDIS_URL,
        socket_connect_timeout=3,
        socket_timeout=3,
        decode_responses=True,
    )


def check_redis_connection():
    if not settings.REDIS_URL:
        return {
            "status": "not_configured"
        }

    try:
        redis_client = get_redis_client()
        redis_client.ping()

        return {
            "status": "ok"
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }


def enqueue_order_job(order_data):
    if not settings.REDIS_URL:
        return {
            "status": "not_configured"
        }

    try:
        redis_client = get_redis_client()

        redis_client.rpush(
            "cloudmart:order_jobs",
            json.dumps(order_data, default=str)
        )

        return {
            "status": "queued",
            "queue": "cloudmart:order_jobs"
        }

    except Exception as error:
        return {
            "status": "error",
            "message": str(error)
        }
