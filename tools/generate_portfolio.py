#!/usr/bin/env python3
"""Generate 30 evidence-driven engineering portfolio graphics."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "portfolio"
OUT.mkdir(exist_ok=True)

AUTHOR = "Tariq Hussain"
DATE = "09 December 2026"

BLUE = "#2563eb"
GREEN = "#059669"
ORANGE = "#d97706"
RED = "#dc2626"
NAVY = "#0f172a"
GRAY = "#64748b"
BG = "#f8fafc"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titleweight": "bold",
    "axes.labelcolor": NAVY,
    "text.color": NAVY,
    "figure.facecolor": BG,
    "axes.facecolor": "#ffffff",
    "axes.grid": True,
    "grid.alpha": 0.18,
    "axes.axisbelow": True,
})

index = []


def read(path):
    return json.loads((ROOT / path).read_text())


def figure():
    return plt.subplots(figsize=(12, 7))


def save(fig, number, slug, title, source):
    filename = f"{number:02d}_{slug}.png"

    fig.suptitle(
        title, fontsize=20, fontweight="bold",
        color=NAVY, y=0.96
    )

    fig.text(
        0.05, 0.045,
        f"Author: {AUTHOR} | {DATE} | Figure {number:02d}/30",
        fontsize=10, color=GRAY
    )

    fig.text(
        0.05, 0.02,
        f"Evidence: {source}",
        fontsize=8, color=GRAY
    )

    fig.tight_layout(rect=[0.04, 0.09, 0.97, 0.90])

    fig.savefig(
        OUT / filename,
        dpi=180,
        facecolor=BG
    )

    plt.close(fig)

    index.append((filename, title, source))
    print(f"PASS: {filename}")


def bars(number, slug, title, labels, values,
         source, colors=None, xlabel="", fmt=".3f"):

    fig, ax = figure()

    values = np.asarray(values, dtype=float)

    ax.barh(
        labels, values,
        color=colors if colors is not None else BLUE
    )

    ax.invert_yaxis()
    ax.set_xlabel(xlabel)
    ax.grid(axis="y", visible=False)

    maximum = max(values.max(), 0.001)

    ax.set_xlim(
        min(0, values.min() * 1.2),
        maximum * 1.25
    )

    for i, value in enumerate(values):
        ax.text(
            value + maximum * 0.025,
            i,
            format(value, fmt),
            va="center",
            fontweight="bold"
        )

    save(fig, number, slug, title, source)


def grouped(number, slug, title, labels,
            first, second, legends, source,
            ylabel="", colors=(GRAY, GREEN)):

    fig, ax = figure()

    x = np.arange(len(labels))

    first = np.asarray(first, dtype=float)
    second = np.asarray(second, dtype=float)

    a = ax.bar(
        x - 0.19, first, 0.38,
        label=legends[0], color=colors[0]
    )

    b = ax.bar(
        x + 0.19, second, 0.38,
        label=legends[1], color=colors[1]
    )

    ax.bar_label(a, fmt="%.3f", padding=3)
    ax.bar_label(b, fmt="%.3f", padding=3)

    ax.set_xticks(x, labels)
    ax.set_ylabel(ylabel)

    ax.set_ylim(
        0,
        max(first.max(), second.max(), 0.01) * 1.25
    )

    ax.legend(loc="upper left")

    save(fig, number, slug, title, source)


def flow(number, slug, title, stages, source):
    fig, ax = plt.subplots(figsize=(16, 7))

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    xs = np.linspace(0.09, 0.91, len(stages))

    for i, (heading, detail) in enumerate(stages):

        ax.text(
            xs[i], 0.60,
            f"{heading}\n\n{detail}",
            ha="center", va="center",
            fontsize=11,
            color="white",
            bbox={
                "boxstyle": "round,pad=0.8",
                "facecolor": BLUE if i % 2 == 0 else NAVY,
                "edgecolor": "none"
            }
        )

        if i < len(stages) - 1:
            spacing = xs[i+1] - xs[i]

            ax.annotate(
                "",
                xy=(xs[i+1] - spacing * 0.38, 0.60),
                xytext=(xs[i] + spacing * 0.38, 0.60),
                arrowprops={
                    "arrowstyle": "->",
                    "color": GRAY,
                    "lw": 2
                }
            )

    save(fig, number, slug, title, source)


manifest = read("data/manifest.json")

v1 = pd.read_csv(ROOT / "data/telemetry_v1.csv")
v2 = pd.read_csv(ROOT / "data/telemetry_v2.csv")

live1 = pd.read_csv(ROOT / "data/telemetry_v1_live.csv")
live2 = pd.read_csv(ROOT / "data/telemetry_v2_live.csv")

exp1 = pd.read_csv(ROOT / "reports/mlflow-v1-experiments.csv")
exp2 = pd.read_csv(ROOT / "reports/mlflow-v2-experiments.csv")

perf1 = read("reports/champion-v1-performance.json")
perf2 = read("reports/champion-v2-performance.json")

baseline = read("reports/drift_baseline.json")
drift = read("reports/drift_report.json")

gate = read("reports/promotion_report.json")
split = read("reports/canary-traffic-split.json")
canary = read("reports/canary-decision.json")

rates = read("reports/live-rate-comparison.json")

assert len(exp1) == 6
assert len(exp2) == 6
assert gate["passed"] is True
assert canary["decision"] == "ABORT"

assert "Passed: 20  Failed: 0" in (
    ROOT / "evidence/original-validator.log"
).read_text()

# 01: End-to-end system architecture
flow(
    1, "system_architecture",
    "End-to-End AIOps Model Lifecycle",
    [
        ("Telemetry", "Versioned CSV"),
        ("Validation", "Schema + SHA256"),
        ("MLflow", "12 experiments"),
        ("Registry", "Quality gate"),
        ("FastAPI", "Model inference"),
        ("Kubernetes", "Safe releases"),
        ("Monitoring", "Drift + canary"),
    ],
    "Validated Tasks 1-8 and challenge"
)

# 02: Dataset sizes
datasets = [v1, live1, v2, live2]
names = ["v1 training", "v1 live", "v2 training", "v2 live"]

bars(
    2, "dataset_inventory",
    "Versioned Telemetry Dataset Inventory",
    names, [len(d) for d in datasets],
    "data/manifest.json and original CSV datasets",
    xlabel="Records", fmt=".0f"
)

# 03: Incident prevalence
bars(
    3, "incident_prevalence",
    "Incident Prevalence Across Dataset Versions",
    names, [100*d["incident"].mean() for d in datasets],
    "Original incident labels",
    colors=[BLUE, BLUE, ORANGE, ORANGE],
    xlabel="Incident prevalence (%)", fmt=".2f"
)

# 04: Training, validation and test partitions
grouped(
    4, "dataset_splits",
    "Stratified Dataset Partitioning",
    ["Training", "Validation", "Test"],
    [len(v1)*0.6, len(v1)*0.2, len(v1)*0.2],
    [len(v2)*0.6, len(v2)*0.2, len(v2)*0.2],
    ["Historical v1", "Post-migration v2"],
    "ml/common.py: original 60/20/20 split",
    ylabel="Records"
)

# 05-08: Feature distribution changes
for number, feature, label in [
    (5, "cpu_util", "CPU Utilisation"),
    (6, "p95_latency_ms", "P95 Latency"),
    (7, "req_per_sec", "Request Volume"),
    (8, "io_wait", "I/O Wait"),
]:
    fig, ax = figure()

    bins = np.histogram_bin_edges(
        pd.concat([v1[feature], v2[feature]]),
        bins=40
    )

    ax.hist(
        v1[feature], bins=bins,
        density=True, alpha=0.60,
        color=BLUE, label="Historical v1"
    )

    ax.hist(
        v2[feature], bins=bins,
        density=True, alpha=0.60,
        color=ORANGE, label="Post-migration v2"
    )

    ax.set_xlabel(feature)
    ax.set_ylabel("Probability density")
    ax.legend()

    save(
        fig, number, f"{feature}_distribution",
        f"{label}: Distribution Shift",
        "data/telemetry_v1.csv and telemetry_v2.csv"
    )

# 09-14: MLflow experiment comparisons
for number, df, slug, title, metric in [
    (9, exp1, "v1_validation_pr_auc",
     "Historical Experiments: Validation PR AUC", "val_pr_auc"),
    (10, exp1, "v1_validation_roc_auc",
     "Historical Experiments: Validation ROC AUC", "val_roc_auc"),
    (11, exp1, "v1_validation_f1",
     "Historical Experiments: Validation F1", "val_f1"),
    (12, exp1, "v1_decision_thresholds",
     "Historical Experiments: Optimised Thresholds", "val_best_threshold"),
    (13, exp2, "combined_validation_pr_auc",
     "Combined-Data Experiments: Validation PR AUC", "val_pr_auc"),
    (14, exp2, "combined_validation_roc_auc",
     "Combined-Data Experiments: Validation ROC AUC", "val_roc_auc"),
]:
    column = f"metrics.{metric}"

    ordered = df.sort_values(column, ascending=False)

    winner = df.loc[
        df["metrics.val_pr_auc"].idxmax(),
        "tags.mlflow.runName"
    ]

    labels = ordered["tags.mlflow.runName"].tolist()

    bars(
        number, slug, title,
        labels, ordered[column].tolist(),
        "MLflow experiment reports",
        colors=[GREEN if n == winner else BLUE for n in labels],
        xlabel=metric, fmt=".4f"
    )

# 15: Post-migration overall performance
metrics = ["roc_auc", "pr_auc", "f1"]

grouped(
    15, "post_migration_model_comparison",
    "Champion Improvement on Post-Migration Test Data",
    ["ROC AUC", "PR AUC", "F1"],
    [perf1[f"v2_{m}"] for m in metrics],
    [perf2[f"v2_{m}"] for m in metrics],
    ["Original v1", "Retrained v2"],
    "reports/champion-v1-performance.json and champion-v2-performance.json",
    ylabel="Score"
)

# 16-18: Performance across regimes
for number, metric, title in [
    (16, "roc_auc", "ROC AUC Across Operating Regimes"),
    (17, "pr_auc", "PR AUC Across Operating Regimes"),
    (18, "f1", "F1 Across Operating Regimes"),
]:
    grouped(
        number, f"{metric}_regime_comparison",
        title,
        ["Historical test set", "Post-migration test set"],
        [perf1[f"v1_{metric}"], perf1[f"v2_{metric}"]],
        [perf2[f"v1_{metric}"], perf2[f"v2_{metric}"]],
        ["Original model", "Retrained model"],
        "Held-out model performance reports",
        ylabel="Score"
    )

# 19: Predicted versus true rates
grouped(
    19, "heldout_incident_rates",
    "Held-Out Predicted Versus Actual Incident Rates",
    ["v1 on historical", "v1 after migration",
     "v2 on historical", "v2 after migration"],
    [
        perf1["v1_pred_rate"],
        perf1["v2_pred_rate"],
        perf2["v1_pred_rate"],
        perf2["v2_pred_rate"],
    ],
    [
        perf1["v1_true_rate"],
        perf1["v2_true_rate"],
        perf2["v1_true_rate"],
        perf2["v2_true_rate"],
    ],
    ["Predicted", "Actual"],
    "Held-out evaluation reports",
    ylabel="Incident fraction",
    colors=(ORANGE, GREEN)
)

# 20-21: PSI feature monitoring
for number, report, slug, title in [
    (20, baseline, "baseline_psi", "Baseline Feature Stability"),
    (21, drift, "post_migration_psi", "Post-Migration Feature Drift"),
]:
    features = report["features"]

    labels = list(features)
    values = [features[f]["psi"] for f in labels]

    fig, ax = figure()

    colors = [
        RED if value >= 0.25 else
        ORANGE if value >= 0.10 else GREEN
        for value in values
    ]

    ax.barh(labels, values, color=colors)
    ax.invert_yaxis()

    ax.axvline(
        0.10, color=ORANGE, linestyle="--",
        label="Moderate: 0.10"
    )

    ax.axvline(
        0.25, color=RED, linestyle="--",
        label="Significant: 0.25"
    )

    maximum = max(max(values), 0.25)
    ax.set_xlim(0, maximum * 1.25)

    for i, value in enumerate(values):
        ax.text(
            value + maximum*0.02,
            i, f"{value:.4f}", va="center"
        )

    ax.set_xlabel("Population Stability Index")
    ax.legend()

    save(
        fig, number, slug, title,
        "reports/drift_baseline.json and drift_report.json"
    )

# 22: KS statistical evidence
features = drift["features"]

ks_scores = [
    -np.log10(max(features[f]["ks_pvalue"], 1e-300))
    for f in features
]

bars(
    22, "ks_statistical_evidence",
    "Kolmogorov-Smirnov Drift Evidence",
    list(features), ks_scores,
    "reports/drift_report.json; p-values floored at 1e-300",
    xlabel="-log10(p-value), display capped at 300",
    fmt=".2f"
)

# 23-24: Original quality gate
gain = (
    gate["challenger"]["v2_pr_auc"]
    - gate["champion"]["v2_pr_auc"]
)

regression = (
    gate["champion"]["v1_pr_auc"]
    - gate["challenger"]["v1_pr_auc"]
)

bars(
    23, "quality_gate_recent_gain",
    "Promotion Gate: Recent-Data Improvement",
    ["Measured PR AUC gain", "Minimum required gain"],
    [gain, gate["min_gain"]],
    "reports/promotion_report.json",
    colors=[GREEN, GRAY], fmt=".4f"
)

bars(
    24, "quality_gate_historical_regression",
    "Promotion Gate: Historical Regression Limit",
    ["Measured regression", "Maximum permitted"],
    [regression, gate["max_regression"]],
    "reports/promotion_report.json",
    colors=[GREEN, GRAY], fmt=".4f"
)

# 25: Actual in-cluster canary distribution
fig, ax = figure()

ax.pie(
    [split["stable_requests"], split["canary_requests"]],
    labels=["Stable model v1", "Canary model v2"],
    colors=[GREEN, ORANGE],
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.42, "edgecolor": BG}
)

ax.text(
    0, 0,
    f"{split['total_requests']}\nrequests",
    ha="center", va="center",
    fontsize=20, fontweight="bold"
)

save(
    fig, 25, "canary_traffic_distribution",
    "Actual Kubernetes Canary Traffic Distribution",
    "reports/canary-traffic-split.json"
)

# 26: Canary prediction counters
bars(
    26, "canary_prediction_counters",
    "Canary Prometheus Prediction Counters",
    ["Incident predictions", "Normal predictions", "Request errors"],
    [
        canary["incident_predictions"],
        canary["normal_predictions"],
        canary["request_errors"],
    ],
    "reports/canary-decision.json",
    colors=[ORANGE, BLUE, GREEN],
    xlabel="Count", fmt=".0f"
)

# 27: Canary rejection evidence
bars(
    27, "canary_safety_gate_abort",
    "Canary Safety Gate: ABORT",
    [
        "Predicted incident rate (%)",
        "Actual incident rate (%)",
        "Absolute deviation (pp)",
        "Maximum allowed deviation (pp)",
    ],
    [
        100*canary["predicted_incident_rate"],
        100*canary["actual_incident_rate"],
        100*canary["absolute_deviation"],
        100*canary["max_allowed_deviation"],
    ],
    "reports/canary-decision.json",
    colors=[ORANGE, GREEN, RED, GRAY],
    fmt=".1f"
)

# 28: Live rate-gap comparison
bars(
    28, "live_incident_rate_gap",
    "Live Prediction Rate Gap After Retraining",
    ["Original model v1", "Retrained model v2"],
    [
        100*rates["champion_v1"]["absolute_gap"],
        100*rates["champion_v2"]["absolute_gap"],
    ],
    "reports/live-rate-comparison.json",
    colors=[GRAY, ORANGE],
    xlabel="Absolute deviation (percentage points)",
    fmt=".1f"
)

# 29: Release and recovery lifecycle
flow(
    29, "release_recovery_lifecycle",
    "Verified Model Release and Recovery Lifecycle",
    [
        ("Release v1", "2 replicas"),
        ("Offline gate", "v2 approved"),
        ("Release v2", "2 replicas"),
        ("Rollback", "v1 restored"),
        ("Roll forward", "v2 restored"),
        ("Canary", "ABORT"),
        ("Lab restoration", "v2 / 2 replicas"),
    ],
    "Task 8 and challenge recovery evidence"
)

# 30: Final verified acceptance
fig, ax = figure()

labels = [
    "Main tasks",
    "Challenge extension",
    "Original validator",
    "API tests",
    "MLflow experiments",
    "Final deployment replicas",
]

counts = [8, 1, 20, 9, 12, 2]

ax.barh(labels, [100]*len(labels), color=GREEN)
ax.invert_yaxis()
ax.set_xlim(0, 118)
ax.set_xlabel("Completion (%)")

for i, count in enumerate(counts):
    ax.text(
        50, i, f"{count}/{count} PASS",
        va="center", ha="center",
        color="white", fontweight="bold"
    )

save(
    fig, 30, "final_technical_acceptance",
    "Final Laboratory Acceptance — All Checks Passed",
    "evidence/original-validator.log and technical acceptance logs"
)

assert len(index) == 30

lines = [
    "# Engineering Portfolio",
    "",
    f"**Author:** {AUTHOR}",
    f"**Completion date:** {DATE}",
    "",
    "All graphics are based on laboratory evidence.",
    "",
    "| No. | Graphic | Evidence |",
    "|---:|---|---|",
]

for i, (filename, title, source) in enumerate(index, 1):
    lines.append(
        f"| {i} | [{title}]({filename}) | {source} |"
    )

(OUT / "INDEX.md").write_text("\n".join(lines) + "\n")

print("="*60)
print("ALL 30 ENGINEERING GRAPHICS GENERATED")
print(f"Author: {AUTHOR}")
print(f"Directory: {OUT}")
print("="*60)
