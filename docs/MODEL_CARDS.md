# Model Cards

Author: Tariq Hussain

## Version 1

- Experiment: v1-logreg-2
- Training data: historical v1
- Threshold: 0.658184
- Image: incident-api:1.0.0
- Registry alias: previous

## Version 2

- Experiment: v1+v2-hist_gb-5
- Training data: historical and migrated v1+v2
- Threshold: 0.285984
- Image: incident-api:1.1.0
- Registry alias: champion

## Post-Migration Evaluation

| Metric | v1 | v2 |
|---|---:|---:|
| ROC AUC | 0.7839 | 0.8654 |
| PR AUC | 0.6703 | 0.7948 |
| F1 | 0.6204 | 0.7042 |

## Limitations

Training data is synthetic. Model v2 improves ranking
performance but still overpredicts live incident rates.

The operational canary returned ABORT. Further threshold
calibration and independent evaluation are necessary before
considering a real production release.

The laboratory uses held-out test sets in its promotion gate.
A production workflow should retain an additional untouched
final evaluation set.

See reports/champion-v1-performance.json and
reports/champion-v2-performance.json for exact measurements.
