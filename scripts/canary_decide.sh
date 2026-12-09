#!/usr/bin/env bash
set -euo pipefail

BASE="$HOME/aiops-lab"
source "$BASE/env.sh"

NS=aiops-ml
PORT=8081

test "$(kubectl config current-context)" = kind-aiops

echo "========== IDENTIFY ACTIVE CANARY POD =========="

POD=$(kubectl -n "$NS" get pods \
    -l app=incident-api,track=canary \
    -o json | jq -er '
    [
        .items[] |
        select(.metadata.deletionTimestamp == null) |
        select(.status.phase == "Running") |
        select(.status.containerStatuses[0].ready == true) |
        .metadata.name
    ] |
    if length == 1
    then .[0]
    else error("Expected exactly one ready canary")
    end')

echo "Canary pod: $POD"

echo "========== VERIFY PORT 8081 AVAILABLE =========="

if ss -ltnH "sport = :$PORT" | grep -q .
then
    echo "STOP: Canary port already occupied"
    exit 1
fi

echo "========== PORT FORWARD DIRECTLY TO CANARY =========="

kubectl -n "$NS" port-forward \
    "pod/$POD" "$PORT:8000" \
    --address 127.0.0.1 \
    > evidence/canary-port-forward.log 2>&1 &

PF_PID=$!

cleanup() {
    kill "$PF_PID" 2>/dev/null || true
    wait "$PF_PID" 2>/dev/null || true
}

trap cleanup EXIT

for _ in $(seq 1 30)
do
    if curl -sf "http://127.0.0.1:$PORT/readyz" >/dev/null
    then
        break
    fi

    sleep 1
done

echo "========== VERIFY DIRECT CANARY MODEL =========="

curl -fsS "http://127.0.0.1:$PORT/model" \
    > reports/canary-model.json

jq -e '.model_version == "2"' \
    reports/canary-model.json

echo "========== CAPTURE INITIAL PROMETHEUS COUNTERS =========="

curl -fsS "http://127.0.0.1:$PORT/metrics" \
    > reports/canary-metrics-before.prom

echo "========== REPLAY 2000 POST-MIGRATION RECORDS =========="

RC=0

python ml/send_traffic.py \
    --url "http://127.0.0.1:$PORT" \
    --csv data/telemetry_v2_live.csv \
    --out data/window_canary.csv \
    | tee reports/canary-replay.txt || RC=$?

echo "Replay exit code: $RC"

echo "========== CAPTURE FINAL PROMETHEUS COUNTERS =========="

METRICS_RC=0

curl -fsS "http://127.0.0.1:$PORT/metrics" \
    > reports/canary-metrics-after.prom || METRICS_RC=$?

echo "Metrics collection exit code: $METRICS_RC"

echo "========== EXECUTE ORIGINAL CANARY QUALITY GATE =========="

python - "$RC" "$METRICS_RC" <<'PY'
import json
import re
import sys
from pathlib import Path

import pandas as pd

from prometheus_client.parser import (
    text_string_to_metric_families
)

replay_rc = int(sys.argv[1])
metrics_rc = int(sys.argv[2])


def counters(filename):
    result = {
        "incident": 0.0,
        "normal": 0.0
    }

    text = Path(filename).read_text()

    for family in text_string_to_metric_families(text):
        for sample in family.samples:

            if sample.name != "incident_predictions_total":
                continue

            if sample.labels.get("model_version") != "2":
                continue

            outcome = sample.labels.get("outcome")

            if outcome in result:
                result[outcome] += sample.value

    return result


before = counters("reports/canary-metrics-before.prom")
after = counters("reports/canary-metrics-after.prom")

incident = after["incident"] - before["incident"]
normal = after["normal"] - before["normal"]
total = incident + normal

df = pd.read_csv("data/telemetry_v2_live.csv")

actual = float(df["incident"].mean())

predicted = (
    incident / total
    if total > 0 and incident >= 0 and normal >= 0
    else None
)

gap = (
    abs(predicted - actual)
    if predicted is not None
    else None
)

text = Path("reports/canary-replay.txt").read_text()

match = re.search(r"errors=(\d+)", text)

errors = int(match.group(1)) if match else None

traffic_ok = (
    replay_rc == 0
    and metrics_rc == 0
    and errors == 0
    and total == len(df)
    and incident >= 0
    and normal >= 0
)

rate_ok = (
    gap is not None
    and gap <= 0.10
)

reasons = [
    "PASS: Zero errors and complete prediction count"
    if traffic_ok else
    "FAIL: Replay errors, invalid metrics or incomplete prediction count"
]

if gap is not None:

    reasons.append(
        f"{'PASS' if rate_ok else 'FAIL'}: "
        f"Incident-rate deviation={gap:.4f}, limit=0.1000"
    )

else:
    reasons.append("FAIL: No valid prediction ratio")

decision = (
    "PROMOTE"
    if traffic_ok and rate_ok
    else "ABORT"
)

report = {
    "model_version": "2",
    "request_errors": errors,
    "replay_exit_code": replay_rc,
    "metrics_exit_code": metrics_rc,
    "expected_predictions": len(df),
    "total_predictions": int(total),
    "incident_predictions": int(incident),
    "normal_predictions": int(normal),
    "predicted_incident_rate": predicted,
    "actual_incident_rate": actual,
    "absolute_deviation": gap,
    "max_allowed_deviation": 0.10,
    "traffic_ok": traffic_ok,
    "rate_ok": rate_ok,
    "decision": decision,
    "reasons": reasons
}

Path("reports/canary-decision.json").write_text(
    json.dumps(report, indent=2)
)

print(json.dumps(report, indent=2))

for reason in reasons:
    print(reason)

print(f"DECISION: {decision}")
PY

DECISION=$(jq -er '.decision' reports/canary-decision.json)

cleanup
trap - EXIT

case "$DECISION" in

    PROMOTE)
        echo "PROMOTE: Canary satisfies both conditions"

        kubectl -n "$NS" set image \
            deployment/incident-api \
            api=incident-api:1.1.0

        kubectl -n "$NS" rollout status \
            deployment/incident-api \
            --timeout=180s

        kubectl -n "$NS" delete \
            deployment incident-api-canary \
            --wait=true
        ;;

    ABORT)
        echo "ABORT: Canary failed the required metric gate"

        kubectl -n "$NS" delete \
            deployment incident-api-canary \
            --wait=true

        echo "Stable deployment retained on previous model"
        ;;

    *)
        echo "FAIL: Invalid canary decision"
        exit 1
        ;;
esac

echo "PASS: Automated canary decision executed"
