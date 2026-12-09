# Security and Reliability

Author: Tariq Hussain

## Implemented Controls

- Non-root container UID 10001.
- Disabled privilege escalation.
- Read-only container root filesystem in Kubernetes.
- Writable temporary emptyDir volume.
- CPU and memory requests and limits.
- Separate readiness and liveness probes.
- Strict API schema validation.
- Localhost-only port forwarding.
- Pinned dependencies.
- SHA-256 artifact integrity verification.
- Fail-closed promotion gate.
- Automated canary rejection.

## Repository Security

Exclude virtual environments, downloaded binaries,
live MLflow runtime storage, credentials and PID files
from public version control.

Preserve synthetic datasets, frozen model artifacts,
validation reports and reproducible source code.

## Limitations

Production use would require additional authentication,
TLS, network isolation, secrets management, vulnerability
scanning and formal release approval.

Only deserialize trusted joblib and pickle artifacts.
The successful offline gate does not override the canary rejection.
