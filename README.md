# CloudMart Order Pipeline

A local order-processing system built with FastAPI, PostgreSQL, Redis and a Python worker. The API stores an order and queues a job; the worker updates the persisted order to `processed`.

[Interactive browser edition](https://lakshaywalia.com/demos/browser/?project=cloudmart-order-pipeline) · [Portfolio](https://lakshaywalia.com/projects.html)

## Run the actual backend locally

Generate a local demo password and set `DEMO_DB_PASSWORD` in your shell, then run:

```bash
docker compose up --build -d
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/products
curl -X POST http://127.0.0.1:8000/orders -H "Content-Type: application/json" -d '{"product_id":1,"quantity":1}'
curl http://127.0.0.1:8000/orders
```

On PowerShell, set the variable with `$env:DEMO_DB_PASSWORD = "your-generated-local-value"`. On macOS/Linux use `export DEMO_DB_PASSWORD="your-generated-local-value"`. Do not commit the value.

API documentation is at <http://127.0.0.1:8000/docs>. Stop with `docker compose down`. The demo volume keeps its local data unless you explicitly remove it.

## Scope

The implemented flow is local API → PostgreSQL → Redis → worker → persisted status. Cloud infrastructure, GitOps delivery and observability listed in the learning plan are future work. The portfolio browser edition uses fictional browser-local state and does not run this backend.

## Validation

The repository includes backend route tests. Run `pytest` from `apps/backend` after installing its requirements. The worker is also checked in an isolated local integration flow before publication.

## Verified order flow

A fresh local API and worker build passed five backend tests. An order was created as `pending`, processed through Redis by the worker, and returned from PostgreSQL as `processed`.

![CloudMart API returning a processed order from the local database](docs/screenshots/processed-order.jpg)
