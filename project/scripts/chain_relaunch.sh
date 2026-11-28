#!/usr/bin/env bash
# Wait until the current run_all.py exits, then relaunch (picks up the CURRENT_PLAN). Idempotent with launch.sh's lock.
cd "$(dirname "$0")/.." || exit 1
while pgrep -f "run_all.py --mode full" >/dev/null; do sleep 60; done
bash scripts/launch.sh "$@" >> logs/chain_relaunch.log 2>&1
