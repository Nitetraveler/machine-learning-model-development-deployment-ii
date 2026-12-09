#!/usr/bin/env python3
"""Champion/challenger quality gate. Exit 0 = promoted, 2 = rejected."""
import argparse
import datetime as dt
import json
import sys

from mlflow import MlflowClient

from common import MODEL_NAME
from evaluate import evaluate_alias


def gate(champion, challenger, min_gain, max_regression):
    """Require recent-data improvement without excessive forgetting."""

    gain = (
        challenger["v2_pr_auc"] -
        champion["v2_pr_auc"]
    )

    regression = (
        champion["v1_pr_auc"] -
        challenger["v1_pr_auc"]
    )

    recent_ok = (
        challenger["v2_pr_auc"] >=
        champion["v2_pr_auc"] + min_gain
    )

    historical_ok = (
        challenger["v1_pr_auc"] >=
        champion["v1_pr_auc"] - max_regression
    )

    reasons = [
        f"{'PASS' if recent_ok else 'FAIL'} "
        f"recent-data gain {gain:+.4f} >= {min_gain:.4f}",

        f"{'PASS' if historical_ok else 'FAIL'} "
        f"v1 regression {regression:+.4f} <= {max_regression:.4f}",
    ]

    return recent_ok and historical_ok, reasons


def main():
    p = argparse.ArgumentParser()

    p.add_argument(
        "--min-gain", type=float, default=0.01
    )

    p.add_argument(
        "--max-regression", type=float, default=0.05
    )

    args = p.parse_args()

    client = MlflowClient()

    champion = evaluate_alias("champion")
    challenger = evaluate_alias("challenger")

    print(
        f"{'metric':<10} "
        f"{'champion v' + champion['version']:>14} "
        f"{'challenger v' + challenger['version']:>16}"
    )

    for m in [
        "v1_pr_auc",
        "v2_pr_auc",
        "v1_roc_auc",
        "v2_roc_auc",
        "v2_f1",
    ]:
        print(
            f"{m:<10} "
            f"{champion[m]:>14.4f} "
            f"{challenger[m]:>16.4f}"
        )

    passed, reasons = gate(
        champion,
        challenger,
        args.min_gain,
        args.max_regression,
    )

    for r in reasons:
        print(" ", r)

    report = {
        "timestamp": dt.datetime.now(
            dt.timezone.utc
        ).isoformat(timespec="seconds"),
        "champion": champion,
        "challenger": challenger,
        "passed": passed,
        "reasons": reasons,
        "min_gain": args.min_gain,
        "max_regression": args.max_regression,
    }

    with open("reports/promotion_report.json", "w") as fh:
        json.dump(report, fh, indent=2)

    if not passed:
        client.set_model_version_tag(
            MODEL_NAME,
            challenger["version"],
            "promotion",
            "rejected",
        )

        print(
            f"REJECTED: champion stays at version "
            f"{champion['version']}"
        )

        sys.exit(2)

    client.set_registered_model_alias(
        MODEL_NAME,
        "previous",
        champion["version"],
    )

    client.set_registered_model_alias(
        MODEL_NAME,
        "champion",
        challenger["version"],
    )

    client.delete_registered_model_alias(
        MODEL_NAME, "challenger"
    )

    client.set_model_version_tag(
        MODEL_NAME,
        challenger["version"],
        "promotion",
        "approved",
    )

    print(
        f"PROMOTED: champion -> version "
        f"{challenger['version']} "
        f"(previous -> version {champion['version']})"
    )


if __name__ == "__main__":
    main()
