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