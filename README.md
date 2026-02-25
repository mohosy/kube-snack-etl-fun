# kube-snack-etl-fun

A simple, fun ETL mini-project.

It generates fictional snack orders from space stations, transforms them into a snack leaderboard, and writes a summary artifact. It also includes an optional Kubernetes CronJob manifest for scheduled runs.

## Why this one is simple + fun
- Tiny codebase
- Deterministic output for easy demos
- Local run in one command
- Optional K8s scheduling without heavy infra

## What it does
1. Generate snack orders (`raw jsonl`)
2. Aggregate totals + mood score (`summary json`)
3. Pick a `snack_of_the_day`

## Quick start
```bash
python3 -m pip install -r requirements-dev.txt
make demo
```

## Output files
- `.data/raw/<run_id>.jsonl`
- `.data/summary/<run_id>.json`

## Kubernetes (optional)
```bash
make k8s-apply
```

This creates a namespace and a CronJob that runs the ETL container hourly.

## Example summary shape
```json
{
  "run_id": "demo-20260225T000000Z",
  "order_count": 120,
  "snack_of_the_day": "Cosmo Chips",
  "leaderboard": [
    {"snack": "Cosmo Chips", "total_qty": 180, "mood_score": 420}
  ]
}
```
