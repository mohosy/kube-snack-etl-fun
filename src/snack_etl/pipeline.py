from __future__ import annotations

import argparse
import json
from pathlib import Path

from snack_etl.generate import generate_orders
from snack_etl.transform import summarize_orders
from snack_etl.types import SummaryRecord


def run_pipeline(run_id: str, count: int, seed: int, data_dir: Path) -> SummaryRecord:
    raw_dir = data_dir / "raw"
    summary_dir = data_dir / "summary"
    raw_dir.mkdir(parents=True, exist_ok=True)
    summary_dir.mkdir(parents=True, exist_ok=True)

    orders = generate_orders(run_id=run_id, count=count, seed=seed)
    summary = summarize_orders(run_id=run_id, orders=orders)

    raw_path = raw_dir / f"{run_id}.jsonl"
    with raw_path.open("w", encoding="utf-8") as handle:
        for row in orders:
            handle.write(json.dumps(row, sort_keys=True) + "\n")

    summary_path = summary_dir / f"{run_id}.json"
    summary_path.write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")

    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description="Snack ETL fun pipeline")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--count", type=int, default=100)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--data-dir", default=".data")
    args = parser.parse_args()

    summary = run_pipeline(
        run_id=args.run_id,
        count=args.count,
        seed=args.seed,
        data_dir=Path(args.data_dir),
    )
    print(json.dumps(summary, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
