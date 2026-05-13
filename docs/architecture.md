# CloudMart Architecture

CloudMart is a scratch-built enterprise DevOps learning platform.

## Current Local Architecture

```text
User / Browser / curl
        |
        v
CloudMart Backend API
        |
        |---> PostgreSQL
        |        stores orders
        |
        |---> Redis
                 stores order jobs
                  |
                  v
          CloudMart Worker
                  |
                  v
          PostgreSQL order status update
```

## Services

### Backend

The backend is a Python FastAPI service.

Responsibilities:

- Exposes API endpoints
- Handles health checks
- Returns product data
- Creates orders
- Saves orders in PostgreSQL
- Pushes order jobs into Redis

Important endpoints:

```text
GET  /health
GET  /products
POST /orders
GET  /orders
```

### PostgreSQL

PostgreSQL stores order data.

Current table:

```text
orders
```

Fields:

```text
id
product_id
quantity
status
created_at
```

Order statuses currently used:

```text
pending
processed
```

### Redis

Redis is used as a queue.

Queue name:

```text
cloudmart:order_jobs
```

When an order is created, the backend pushes a job into Redis.

### Worker

The worker is a Python background service.

Responsibilities:

- Connects to Redis
- Waits for order jobs
- Reads jobs from the queue
- Processes the order
- Updates order status in PostgreSQL from pending to processed

## Order Flow

```text
1. User sends POST /orders
2. Backend validates request
3. Backend inserts order into PostgreSQL with status pending
4. Backend pushes order job to Redis queue
5. Worker receives job from Redis
6. Worker updates order status to processed
7. User can view updated order using GET /orders
```

## Docker Compose Services

```text
backend
worker
postgres
redis
```

## Local Run Command

```bash
docker compose up -d --build
```

## Local Stop Command

```bash
docker compose down
```

## Health Check

```bash
curl http://localhost:8000/health
```

Expected result:

```json
{
  "status": "ok",
  "service": "cloudmart-backend",
  "version": "0.1.0",
  "environment": "docker-compose",
  "database": {
    "status": "ok"
  },
  "redis": {
    "status": "ok"
  }
}
```

## Create Order

```bash
curl -s -X POST http://localhost:8000/orders \
  -H "Content-Type: application/json" \
  -d '{"product_id": 3, "quantity": 1}' | jq
```

## View Orders

```bash
curl -s http://localhost:8000/orders | jq
```

## View Worker Logs

```bash
docker compose logs worker --tail 50
```

## What This Teaches

This architecture teaches:

- API development
- Database persistence
- Redis queueing
- Background workers
- Docker Compose
- Service-to-service communication
- Health checks
- Logs and troubleshooting
