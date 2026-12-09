# Reproduction Guide

Author: Tariq Hussain

## Requirements

Ubuntu, Python 3.10, Docker, kind, kubectl, Git and jq.

Use an isolated Python environment with requirements-dev.txt
and constraints-compat.txt.

The scripts assume a workspace at ~/aiops-lab.

## Sequence

1. Generate and validate deterministic telemetry datasets.
2. Start the MLflow tracking server.
3. Train six historical configurations.
4. Register and export champion v1.
5. Test the API and build image 1.0.0.
6. Create kind cluster and deploy the stable service.
7. Perform readiness and rollout failure drills.
8. Replay baseline and post-migration traffic.
9. Execute PSI and KS drift detection.
10. Evaluate champion performance on delayed labels.
11. Train six combined-data configurations.
12. Register the challenger and execute the quality gate.
13. Export and test version 2.
14. Build image 1.1.0 and execute the rollout.
15. Verify rollback and roll-forward.
16. Execute the metric-driven canary challenge.
17. Restore the required final deployment.
18. Run the original validator.

Frozen models and measurement reports are retained for
offline review.

Raw MLflow runtime storage is excluded from the public
repository and should be backed up separately.
