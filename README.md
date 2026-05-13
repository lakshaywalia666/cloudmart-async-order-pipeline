# CloudMart Enterprise Platform

CloudMart is a scratch-built enterprise DevOps learning project.

## Goal

Build a professional cloud-native platform from zero using:

- Linux
- Git and GitHub
- Docker
- Docker Compose
- Ansible
- Terraform
- AWS
- ECR
- EKS
- Kubernetes
- Helm
- Argo CD
- GitHub Actions
- Trivy
- SonarQube
- Prometheus
- Grafana
- Loki / EFK
- AWS Secrets Manager
- External Secrets Operator

## Current Architecture

CloudMart currently runs locally using Docker Compose with:

- Backend API: Python FastAPI
- Worker service: Python background worker
- Database: PostgreSQL
- Queue: Redis

## Current Order Flow

```text
POST /orders
  ↓
Backend saves order in PostgreSQL as pending
  ↓
Backend pushes job to Redis queue
  ↓
Worker reads Redis queue
  ↓
Worker updates order status to processed
```

## Environments

- Local: Dell Windows PC with WSL Ubuntu
- Staging: Home server
- Cloud: AWS

## Project Structure

```text
apps/
  frontend/
  backend/
  worker/

infra/
  terraform/
  ansible/

helm/
  cloudmart/

k8s/
  raw-yaml/

gitops/
  apps/
  values/

docs/
.github/
  workflows/
```

## Run Locally

```bash
docker compose up -d --build
```

## Stop Locally

```bash
docker compose down
```

## Test Backend

```bash
cd apps/backend
source .venv/bin/activate
pytest
```

## Useful Commands

Health check:

```bash
curl http://localhost:8000/health
```

Create order:

```bash
curl -s -X POST http://localhost:8000/orders \
  -H "Content-Type: application/json" \
  -d '{"product_id": 3, "quantity": 1}' | jq
```

View orders:

```bash
curl -s http://localhost:8000/orders | jq
```

Worker logs:

```bash
docker compose logs worker --tail 50
```

## Current Status

- Day 0: Workstation setup and project structure completed
- Day 1: Backend API, tests, and Dockerfile completed
- Day 2: Docker Compose, PostgreSQL, Redis, orders API, Redis queue, and worker service completed
