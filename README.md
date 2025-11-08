# Demo DevOps Service

A production-ready Flask microservice demonstrating modern DevOps practices including containerization, orchestration, and comprehensive observability with Prometheus, Grafana, cAdvisor, and Node Exporter.

## Overview

This project showcases a fully observable Flask application with built-in metrics, health checks, and version endpoints. The service is containerized with Docker and can be deployed using either Docker Compose or Kubernetes (Minikube).

## HTTP Endpoints

The Flask service exposes the following endpoints on port 8080:

- **`GET /`** - Returns a personal introduction message
- **`GET /health`** - Health check endpoint returning `{"status": "healthy"}`
- **`GET /version`** - Service version information: `{"service": "demo-devops-service", "version": "1.0.0"}`
- **`GET /metrics`** - Prometheus-compatible metrics in text format:
  - `request_count` (counter) - Total number of HTTP requests received
  - `uptime_seconds` (gauge) - Service uptime in seconds

## Running with Docker Compose

The stack includes five services: the Flask app, Prometheus, Grafana, cAdvisor, and Node Exporter.

### Quick Start

```bash
# Start the entire stack
make compose-up

# Or manually:
docker compose up -d --build
```

### Access the Services

- **Flask App**: http://localhost:8080
- **Prometheus**: http://localhost:9090
- **Grafana**: http://localhost:3000 (admin/admin)
- **cAdvisor**: http://localhost:8081
- **Node Exporter**: http://localhost:9100

### Testing and Logs

```bash
# Test the health endpoint
make test

# View application logs
make logs

# Stop the stack
make compose-down
```

## Observability Components

### Prometheus (Port 9090)
Prometheus scrapes metrics from three targets every 5 seconds:
- **demo-devops-service** (`web:8080/metrics`) - Application metrics
- **cAdvisor** (`cadvisor:8080`) - Container resource usage and performance
- **Node Exporter** (`node-exporter:9100`) - Host system metrics

Data retention is configured for 1 day.

### Grafana (Port 3000)
Pre-configured with Prometheus as the default datasource. Use the credentials `admin/admin` to log in. Create dashboards to visualize application and infrastructure metrics.

### cAdvisor (Port 8081)
Provides real-time container metrics including CPU, memory, network, and filesystem usage for all running containers.

### Node Exporter (Port 9100)
Exposes hardware and OS-level metrics from the host system, including CPU, memory, disk, and network statistics.

## Kubernetes Deployment

Kubernetes manifests are available in the `/k8s` directory for deploying to Minikube.

### Prerequisites

- Minikube installed and running
- kubectl configured

### Deployment Steps

```bash
# Build the image in Minikube's Docker environment
make k8s-build

# Apply all Kubernetes manifests
make k8s-apply

# Check deployment status
make k8s-status

# Forward the service to localhost:8080
make k8s-forward
```

### Kubernetes Resources

The deployment includes:
- **Namespace**: `demo`
- **Deployment**: 2 replicas with liveness and readiness probes
- **Service**: ClusterIP service exposing port 80
- **HorizontalPodAutoscaler**: Scales between 2-6 replicas based on 60% CPU utilization
- **PodDisruptionBudget**: Ensures at least 1 pod remains available during disruptions

Pods are annotated for Prometheus scraping with `prometheus.io/scrape: "true"`.

## Example PromQL Queries

Use these queries in Prometheus or Grafana to monitor the service:

```promql
# Total request count
request_count

# Request rate (requests per second)
rate(request_count[1m])

# Service uptime in hours
uptime_seconds / 3600

# Container memory usage (cAdvisor)
container_memory_usage_bytes{name="web"}

# Container CPU usage (cAdvisor)
rate(container_cpu_usage_seconds_total{name="web"}[1m])

# Host CPU usage (Node Exporter)
100 - (avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[1m])) * 100)

# Host memory usage percentage (Node Exporter)
(1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100
```

## Project Structure

```
.
├── demo-devops-service/
│   ├── app.py              # Flask application
│   ├── requirements.txt    # Python dependencies
│   ├── Dockerfile          # Container image definition
│   └── .dockerignore       # Docker build exclusions
├── k8s/
│   ├── namespace.yaml      # Kubernetes namespace
│   ├── deployment.yaml     # Application deployment
│   ├── service.yaml        # Service definition
│   ├── hpa.yaml            # Horizontal Pod Autoscaler
│   └── pdb.yaml            # Pod Disruption Budget
├── docker-compose.yml      # Multi-container orchestration
├── prometheus.yml          # Prometheus scrape configuration
├── grafana-datasource.yaml # Grafana datasource provisioning
└── Makefile                # Automation commands
```

---

**Author**: Emre Arslan — DevOps Engineer
