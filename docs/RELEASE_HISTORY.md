# Release History

Author: Tariq Hussain

## Release 1.0.0

Historical model version 1 deployed with two stable replicas.

## Failure Drills

- Missing-image rollout failure diagnosed and rolled back.
- Invalid MODEL_DIR blocked by readiness.
- Terminating pods excluded from rollout verification.
- Rollback evidence independently repaired and preserved.
- Multi-platform image import failure repaired.
- Incomplete load-generator output repaired.

## Release 1.1.0

Retrained model version 2 passed the original offline quality
gate and became the registry champion.

Both rollback and roll-forward operations were verified.

## Canary Challenge

- Three stable v1 replicas and one canary v2 replica.
- 155 stable requests and 45 canary requests.
- 2,000 inference predictions.
- Zero request errors.
- Absolute incident-rate deviation: 0.15.
- Permitted deviation: 0.10.
- Automated decision: ABORT.

Stable v1 was retained immediately after rejection.

The final deployment was separately restored to v2 with
two replicas as explicitly required by the laboratory.

![Release Lifecycle](../portfolio/29_release_recovery_lifecycle.png)
