#!/usr/bin/env bash
set -euo pipefail

BASE="$HOME/aiops-lab"

source "$BASE/env.sh"

PIDFILE="$BASE/reports/port-forward.pid"

test "$(kubectl config current-context)" = kind-aiops

if test -s "$PIDFILE"
then
    PID=$(cat "$PIDFILE")

    if ps -p "$PID" >/dev/null 2>&1
    then
        CMD=$(ps -p "$PID" -o args=)

        if [[ "$CMD" == *"kubectl -n aiops-ml port-forward svc/incident-api 8080:80"* ]]
        then
            kill "$PID"

            for _ in $(seq 1 10)
            do
                if ! ps -p "$PID" >/dev/null 2>&1
                then
                    break
                fi
                sleep 1
            done
        else
            echo "STOP: Unexpected port-forward process identity"
            exit 1
        fi
    fi

    rm -f "$PIDFILE"
fi

if ss -ltnH 'sport = :8080' | grep -q .
then
    echo "STOP: Port 8080 already occupied"
    exit 1
fi

nohup kubectl -n aiops-ml port-forward \
    svc/incident-api 8080:80 \
    --address 127.0.0.1 \
    > /tmp/pf.log 2>&1 < /dev/null &

echo $! > "$PIDFILE"

for _ in $(seq 1 30)
do
    if curl -sf http://127.0.0.1:8080/readyz >/dev/null
    then
        echo "port-forward ready on http://127.0.0.1:8080"
        exit 0
    fi

    sleep 1
done

echo "port-forward failed; see /tmp/pf.log"

cat /tmp/pf.log

exit 1
