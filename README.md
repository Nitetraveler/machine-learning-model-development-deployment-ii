# Machine Learning Model Development and Deployment II

## Monitored and Gated Model Releases on Kubernetes

![Tasks](https://img.shields.io/badge/Tasks-8%2F8-brightgreen)
![Validation](https://img.shields.io/badge/Validator-20%2F20-brightgreen)
![Challenge](https://img.shields.io/badge/Challenge-PASS-brightgreen)
![Tests](https://img.shields.io/badge/Tests-9%2F9-brightgreen)
![Portfolio](https://img.shields.io/badge/Graphics-30-blue)
![Canary](https://img.shields.io/badge/Canary-ABORT-orange)

**Author:** Tariq Hussain  
**Completed:** 9 December 2026  
**Environment:** Ubuntu 24.04 LTS

## Project Overview

An end-to-end AIOps machine learning platform implementing
incident prediction, experiment tracking, model registration,
containerised inference, Kubernetes deployment, production drift
detection and automated model release decisions.

![Architecture](portfolio/01_system_architecture.png)

## Technology Stack

- Python 3.10.22
- scikit-learn 1.4.2
- MLflow 2.12.2
- FastAPI 0.110.3
- Prometheus client 0.20.0
- Docker and Kubernetes 1.30.0
- NumPy, pandas and SciPy

## Verified Results

| Deliverable | Result |
|---|---|
| Main tasks | 8/8 PASS |
| Challenge | PASS |
| Original validator | 20/20 PASS |
| API tests | 9/9 PASS |
| MLflow experiments | 12 |
| Original telemetry records | 32,000 |
| Registered models | 2 |
| Significant drift features | 4 |
| Canary distribution requests | 200 |
| Canary inference records | 2,000 |
| Engineering graphics | 30 |
| Final Kubernetes replicas | 2/2 Ready |

## Model Performance

Post-migration held-out test results:

| Metric | Model v1 | Model v2 |
|---|---:|---:|
| ROC AUC | 0.7839 | 0.8654 |
| PR AUC | 0.6703 | 0.7948 |
| F1 | 0.6204 | 0.7042 |

![Performance](portfolio/15_post_migration_model_comparison.png)

## Production Drift Detection

| Feature | PSI | Classification |
|---|---:|---|
| Requests per second | 3.1484 | Significant |
| P95 latency | 1.1010 | Significant |
| CPU utilisation | 0.7071 | Significant |
| I/O wait | 0.5376 | Significant |

![Drift](portfolio/21_post_migration_psi.png)

## Automated Promotion Gate

Both original offline quality rules passed.

| Criterion | Measured | Required |
|---|---:|---:|
| Recent-data PR AUC gain | 0.1245 | >= 0.0100 |
| Historical PR AUC regression | 0.0271 | <= 0.0500 |

Registry champion: version 2.
Registry previous: version 1.

## Canary Release

The observed Service traffic distribution was 77.5% stable
and 22.5% canary.

![Traffic Split](portfolio/25_canary_traffic_distribution.png)

The automated canary gate evaluated 2,000 predictions:

- Request errors: 0
- Predicted incident rate: 50.4%
- Actual incident rate: 35.4%
- Absolute deviation: 15 percentage points
- Permitted deviation: 10 percentage points
- Decision: ABORT

![Canary Gate](portfolio/27_canary_safety_gate_abort.png)

The canary was correctly rejected and stable model v1 retained.
Model v2 was subsequently restored solely to satisfy the original
laboratory's required final deployment state.

This restoration was not a successful canary promotion.

## Final Acceptance

![Acceptance](portfolio/30_final_technical_acceptance.png)

Original laboratory validator: 20 passed, 0 failed.

This project uses synthetic telemetry and is an educational
engineering laboratory, not a production-certified service.

**Engineering portfolio by Tariq Hussain.**

## Technical Documentation

| Document | Description |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | System design |
| [Model Cards](docs/MODEL_CARDS.md) | Model evaluation |
| [Drift Analysis](docs/DRIFT_ANALYSIS.md) | PSI and KS results |
| [Runbook](docs/RUNBOOK.md) | Operational procedures |
| [Security](docs/SECURITY.md) | Security controls |
| [Release History](docs/RELEASE_HISTORY.md) | Release and recovery |
| [Reproduction](docs/REPRODUCTION.md) | Reproduction guide |
| [Validation](docs/VALIDATION.md) | Acceptance evidence |
| [Portfolio](portfolio/INDEX.md) | All 30 graphics |

## Repository Structure

    data/       Versioned synthetic telemetry
    ml/         Machine learning source code
    models/     Frozen model artifacts
    serving/    FastAPI application and Dockerfile
    k8s/        Kubernetes manifests
    scripts/    Operational and validation scripts
    reports/    Experiment and monitoring reports
    evidence/   Validation logs and checksums
    portfolio/  Engineering graphics
    docs/       Technical documentation
    tools/      Portfolio generation utilities
