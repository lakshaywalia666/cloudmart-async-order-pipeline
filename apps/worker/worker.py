import json
import logging
import os
import time

import psycopg
import redis
from psycopg.rows import dict_row

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("cloudmart-worker")

DATABASE_URL = os.getenv("DATABASE_URL", "")
REDIS_URL = os.getenv("REDIS_URL", "")
QUEUE_NAME = os.getenv("QUEUE_NAME", "cloudmart:order_jobs")


def get_database_connection():
    return psycopg.connect(
        DATABASE_URL,
        connect_timeout=3,
        row_factory=dict_row,
    )


def get_redis_client():
    return redis.from_url(
        REDIS_URL,
        socket_connect_timeout=3,
        socket_timeout=10,
        decode_responses=True,
    )


def update_order_status(order_id: int, status: str):
    with get_database_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE orders
                SET status = %s
                WHERE id = %s
                RETURNING id, product_id, quantity, status, created_at;
                """,
                (status, order_id),
            )

            updated_order = cursor.fetchone()

        connection.commit()

    return updated_order


def process_order_job(raw_job: str):
    order_job = json.loads(raw_job)
    order_id = order_job["id"]

    logger.info("Processing order job: %s", order_job)

    updated_order = update_order_status(order_id, "processed")

    logger.info("Order processed successfully: %s", updated_order)


def main():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL is required")

    if not REDIS_URL:
        raise RuntimeError("REDIS_URL is required")

    redis_client = get_redis_client()

    redis_client.ping()
    logger.info("Worker connected to Redis")
    logger.info("Worker listening on queue: %s", QUEUE_NAME)

    while True:
        try:
            try:
            try:
            job = redis_client.blpop(QUEUE_NAME, timeout=5)
        except (redis.exceptions.TimeoutError, redis.exceptions.ConnectionError):
            logger.warning("Queue connection interrupted; retrying")
            time.sleep(1)
            continue
        except (redis.exceptions.TimeoutError, redis.exceptions.ConnectionError):
            logger.warning("Queue connection interrupted; retrying")
            time.sleep(1)
            continue
        except (redis.exceptions.TimeoutError, redis.exceptions.ConnectionError):
            logger.warning("Queue connection interrupted; retrying")
            time.sleep(1)
            continue

        if job is None:
            logger.info("No jobs found. Waiting...")
            continue

        queue_name, raw_job = job
        logger.info("Received job from queue %s", queue_name)

        try:
            process_order_job(raw_job)
        except Exception as error:
            logger.exception("Failed to process job: %s", error)

        time.sleep(1)


if __name__ == "__main__":
    main()
