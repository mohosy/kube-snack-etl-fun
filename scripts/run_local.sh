#!/usr/bin/env bash
set -euo pipefail

RUN_ID="demo-$(date -u +%Y%m%dT%H%M%SZ)"
PYTHONPATH=src python3 -m snack_etl.pipeline --run-id "$RUN_ID" --count 120 --seed 7

echo "Wrote .data/raw/$RUN_ID.jsonl"
echo "Wrote .data/summary/$RUN_ID.json"
