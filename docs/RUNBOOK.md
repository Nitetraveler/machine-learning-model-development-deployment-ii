# Operational Runbook

Author: Tariq Hussain

## Environment

    cd ~/aiops-lab
    source env.sh

## Start MLflow

    ./scripts/start_mlflow.sh
    curl -fsS http://127.0.0.1:5000/health

## Inspect Kubernetes

    kubectl config current-context
    kubectl -n aiops-ml get deployments,pods,services

Confirm that the active context is kind-aiops.

## Inspect Service

    ./scripts/pf.sh
    curl -fsS http://127.0.0.1:8080/readyz
    curl -fsS http://127.0.0.1:8080/model
    curl -fsS http://127.0.0.1:8080/metrics

## Troubleshooting

| Symptom | Investigation |
|---|---|
| ImagePullBackOff | Check image tag and node runtime |
| Readiness HTTP 503 | Check MODEL_DIR and model files |
| Port-forward failure | Restart scripts/pf.sh |
| Drift alert | Inspect PSI and delayed labels |
| Canary rejection | Retain stable model and evidence |

## Controlled Rollback

    kubectl -n aiops-ml rollout undo deployment/incident-api
    kubectl -n aiops-ml rollout status deployment/incident-api
    ./scripts/pf.sh

The registry champion alias is the source of truth for
subsequent releases.

Run the canary decision script only after establishing
the required stable/canary topology.

## Validation

    ./scripts/validate.sh

The original validator requires the live cluster,
MLflow server, both images and two stable v2 replicas.
