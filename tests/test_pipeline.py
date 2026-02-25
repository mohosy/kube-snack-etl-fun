from pathlib import Path

from snack_etl.generate import generate_orders
from snack_etl.pipeline import run_pipeline
from snack_etl.transform import summarize_orders


def test_generate_orders_deterministic() -> None:
    left = generate_orders("run-a", count=40, seed=99)
    right = generate_orders("run-a", count=40, seed=99)
    assert left == right


def test_summarize_orders_has_top_snack() -> None:
    orders = [
        {"snack": "A", "qty": 2, "mood": "happy"},
        {"snack": "B", "qty": 5, "mood": "calm"},
        {"snack": "A", "qty": 3, "mood": "hyped"},
    ]
    summary = summarize_orders("run-x", orders)
    assert summary["snack_of_the_day"] == "A"


def test_run_pipeline_writes_artifacts(tmp_path: Path) -> None:
    summary = run_pipeline("run-z", count=25, seed=3, data_dir=tmp_path)
    assert summary["order_count"] == 25
    assert (tmp_path / "raw" / "run-z.jsonl").exists()
    assert (tmp_path / "summary" / "run-z.json").exists()
