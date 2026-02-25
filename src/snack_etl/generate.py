from __future__ import annotations

import random
from datetime import datetime, timedelta, timezone

from snack_etl.types import OrderRecord

SNACKS = ["Cosmo Chips", "Meteor Muffin", "Zero-G Gummies", "Galaxy Granola"]
PLANETS = ["Mars", "Europa", "Titan", "Luna"]
MOODS = ["happy", "sleepy", "hyped", "calm"]


def generate_orders(run_id: str, count: int, seed: int) -> list[OrderRecord]:
    rng = random.Random(seed)
    base_time = datetime(2026, 2, 25, 0, 0, 0, tzinfo=timezone.utc)

    rows: list[OrderRecord] = []
    for idx in range(count):
        ts = base_time + timedelta(seconds=idx * 10)
        rows.append(
            {
                "order_id": f"{run_id}-{idx:04d}",
                "station": PLANETS[rng.randint(0, len(PLANETS) - 1)],
                "snack": SNACKS[rng.randint(0, len(SNACKS) - 1)],
                "qty": rng.randint(1, 5),
                "mood": MOODS[rng.randint(0, len(MOODS) - 1)],
                "ts_utc": ts.isoformat().replace("+00:00", "Z"),
            }
        )

    return rows
