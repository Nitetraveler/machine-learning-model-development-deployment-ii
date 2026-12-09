#!/usr/bin/env python3
"""Feature drift report: PSI and KS test."""
import argparse
import json
import sys

import numpy as np
import pandas as pd
from scipy.stats import ks_2samp

from common import FEATURES

PSI_MODERATE = 0.10
PSI_SIGNIFICANT = 0.25


def compute_psi(reference, current, bins=10, eps=1e-6):
    """Population Stability Index of current against reference."""

    reference = np.asarray(reference)
    current = np.asarray(current)

    edges = np.unique(
        np.quantile(
            reference,
            np.arange(1, bins) / bins
        )
    )

    n_buckets = len(edges) + 1

    ref_indices = np.searchsorted(
        edges, reference, side="right"
    )

    cur_indices = np.searchsorted(
        edges, current, side="right"
    )

    ref_counts = np.bincount(
        ref_indices, minlength=n_buckets
    )

    cur_counts = np.bincount(
        cur_indices, minlength=n_buckets
    )

    ref_pct = np.clip(
        ref_counts / len(reference), eps, None
    )

    cur_pct = np.clip(
        cur_counts / len(current), eps, None
    )

    psi = np.sum(
        (cur_pct - ref_pct) *
        np.log(cur_pct / ref_pct)
    )

    return float(psi)


def classify(psi):
    if psi >= PSI_SIGNIFICANT:
        return "significant"

    if psi >= PSI_MODERATE:
        return "moderate"

    return "stable"


def self_test():
    rng = np.random.default_rng(0)

    a = rng.normal(0, 1, 50000)
    b = rng.normal(1, 1, 50000)

    same = compute_psi(a, a)
    shifted = compute_psi(a, b)

    print(
        f"psi(identical)={same:.4f}  "
        f"psi(mean shift of 1 sd)={shifted:.4f}"
    )

    assert abs(same) < 1e-9, \
        "identical samples must give PSI 0"

    assert 0.6 < shifted < 1.1, \
        "a 1-sd mean shift should give PSI roughly 0.8-1.0"

    print("self-test OK")


def main():
    p = argparse.ArgumentParser()

    p.add_argument("--reference")
    p.add_argument("--current")
    p.add_argument("--out")
    p.add_argument("--self-test", action="store_true")

    args = p.parse_args()

    if args.self_test:
        self_test()
        return

    ref = pd.read_csv(args.reference)
    cur = pd.read_csv(args.current)

    missing = [
        f for f in FEATURES if f not in cur.columns
    ]

    if missing:
        sys.exit(
            f"current window is missing features: {missing}"
        )

    report = {
        "reference": args.reference,
        "current": args.current,
        "reference_rows": len(ref),
        "current_rows": len(cur),
        "features": {},
    }

    print(
        f"{'feature':<16} {'psi':>8} "
        f"{'ks_pvalue':>10}  status"
    )

    for f in FEATURES:

        psi = compute_psi(
            ref[f].to_numpy(),
            cur[f].to_numpy()
        )

        ks_p = float(
            ks_2samp(ref[f], cur[f]).pvalue
        )

        status = classify(psi)

        report["features"][f] = {
            "psi": round(psi, 4),
            "ks_pvalue": ks_p,
            "status": status,
        }

        print(
            f"{f:<16} {psi:>8.4f} "
            f"{ks_p:>10.4f}  {status}"
        )

    drifted = [
        f for f, v in report["features"].items()
        if v["status"] == "significant"
    ]

    report["drift_detected"] = bool(drifted)
    report["significant_features"] = drifted

    with open(args.out, "w") as fh:
        json.dump(report, fh, indent=2)

    print(
        f"\ndrift_detected={bool(drifted)} "
        f"significant={drifted} -> {args.out}"
    )

    sys.exit(1 if drifted else 0)


if __name__ == "__main__":
    main()
