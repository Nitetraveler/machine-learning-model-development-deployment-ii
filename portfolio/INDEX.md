# Engineering Portfolio

**Author:** Tariq Hussain
**Completion date:** 09 December 2026

All graphics are based on laboratory evidence.

| No. | Graphic | Evidence |
|---:|---|---|
| 1 | [End-to-End AIOps Model Lifecycle](01_system_architecture.png) | Validated Tasks 1-8 and challenge |
| 2 | [Versioned Telemetry Dataset Inventory](02_dataset_inventory.png) | data/manifest.json and original CSV datasets |
| 3 | [Incident Prevalence Across Dataset Versions](03_incident_prevalence.png) | Original incident labels |
| 4 | [Stratified Dataset Partitioning](04_dataset_splits.png) | ml/common.py: original 60/20/20 split |
| 5 | [CPU Utilisation: Distribution Shift](05_cpu_util_distribution.png) | data/telemetry_v1.csv and telemetry_v2.csv |
| 6 | [P95 Latency: Distribution Shift](06_p95_latency_ms_distribution.png) | data/telemetry_v1.csv and telemetry_v2.csv |
| 7 | [Request Volume: Distribution Shift](07_req_per_sec_distribution.png) | data/telemetry_v1.csv and telemetry_v2.csv |
| 8 | [I/O Wait: Distribution Shift](08_io_wait_distribution.png) | data/telemetry_v1.csv and telemetry_v2.csv |
| 9 | [Historical Experiments: Validation PR AUC](09_v1_validation_pr_auc.png) | MLflow experiment reports |
| 10 | [Historical Experiments: Validation ROC AUC](10_v1_validation_roc_auc.png) | MLflow experiment reports |
| 11 | [Historical Experiments: Validation F1](11_v1_validation_f1.png) | MLflow experiment reports |
| 12 | [Historical Experiments: Optimised Thresholds](12_v1_decision_thresholds.png) | MLflow experiment reports |
| 13 | [Combined-Data Experiments: Validation PR AUC](13_combined_validation_pr_auc.png) | MLflow experiment reports |
| 14 | [Combined-Data Experiments: Validation ROC AUC](14_combined_validation_roc_auc.png) | MLflow experiment reports |
| 15 | [Champion Improvement on Post-Migration Test Data](15_post_migration_model_comparison.png) | reports/champion-v1-performance.json and champion-v2-performance.json |
| 16 | [ROC AUC Across Operating Regimes](16_roc_auc_regime_comparison.png) | Held-out model performance reports |
| 17 | [PR AUC Across Operating Regimes](17_pr_auc_regime_comparison.png) | Held-out model performance reports |
| 18 | [F1 Across Operating Regimes](18_f1_regime_comparison.png) | Held-out model performance reports |
| 19 | [Held-Out Predicted Versus Actual Incident Rates](19_heldout_incident_rates.png) | Held-out evaluation reports |
| 20 | [Baseline Feature Stability](20_baseline_psi.png) | reports/drift_baseline.json and drift_report.json |
| 21 | [Post-Migration Feature Drift](21_post_migration_psi.png) | reports/drift_baseline.json and drift_report.json |
| 22 | [Kolmogorov-Smirnov Drift Evidence](22_ks_statistical_evidence.png) | reports/drift_report.json; p-values floored at 1e-300 |
| 23 | [Promotion Gate: Recent-Data Improvement](23_quality_gate_recent_gain.png) | reports/promotion_report.json |
| 24 | [Promotion Gate: Historical Regression Limit](24_quality_gate_historical_regression.png) | reports/promotion_report.json |
| 25 | [Actual Kubernetes Canary Traffic Distribution](25_canary_traffic_distribution.png) | reports/canary-traffic-split.json |
| 26 | [Canary Prometheus Prediction Counters](26_canary_prediction_counters.png) | reports/canary-decision.json |
| 27 | [Canary Safety Gate: ABORT](27_canary_safety_gate_abort.png) | reports/canary-decision.json |
| 28 | [Live Prediction Rate Gap After Retraining](28_live_incident_rate_gap.png) | reports/live-rate-comparison.json |
| 29 | [Verified Model Release and Recovery Lifecycle](29_release_recovery_lifecycle.png) | Task 8 and challenge recovery evidence |
| 30 | [Final Laboratory Acceptance — All Checks Passed](30_final_technical_acceptance.png) | evidence/original-validator.log and technical acceptance logs |
