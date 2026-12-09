# Production Drift Analysis

Author: Tariq Hussain

| Feature | Baseline PSI | Current PSI |
|---|---:|---:|
| CPU utilisation | 0.0049 | 0.7071 |
| Memory utilisation | 0.0110 | 0.0010 |
| I/O wait | 0.0038 | 0.5376 |
| P95 latency | 0.0071 | 1.1010 |
| Requests per second | 0.0055 | 3.1484 |
| Error rate | 0.0103 | 0.0082 |
| GC pause | 0.0105 | 0.0009 |

## Classification

- PSI below 0.10: stable.
- PSI from 0.10 to below 0.25: moderate drift.
- PSI at least 0.25: significant drift.

All baseline features remained stable.

Four post-migration features showed significant drift.

Original champion ROC AUC decreased from 0.8294 to 0.7839.
Delayed labels justified retraining.

The KS test provides supporting statistical evidence.
PR AUC comparisons across regimes must account for
differences in incident prevalence.

![Baseline](../portfolio/20_baseline_psi.png)

![Current Drift](../portfolio/21_post_migration_psi.png)
