# System Architecture

Author: Tariq Hussain

## Lifecycle

Telemetry generation -> Data validation -> Stratified splits ->
MLflow experiments -> Model registry -> Quality gate ->
Docker image -> Kubernetes -> Monitoring -> Retraining.

## Data Contract

Seven operational features:

- cpu_util
- mem_util
- io_wait
- p95_latency_ms
- req_per_sec
- error_rate
- gc_pause_ms

Target: incident.

Datasets are generated deterministically and protected by
SHA-256 fingerprints. Each dataset uses a 60/20/20 stratified
training, validation and testing split.

## Serving Endpoints

| Endpoint | Purpose |
|---|---|
| /healthz | Liveness |
| /readyz | Model readiness |
| /model | Model metadata |
| /predict | Batch inference |
| /metrics | Prometheus monitoring |

## Kubernetes

Two stable replicas, non-root UID 10001, resource limits,
separate health probes and maxUnavailable=0.

![Architecture](../portfolio/01_system_architecture.png)
