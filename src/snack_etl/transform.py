from __future__ import annotations

from collections import defaultdict

from snack_etl.types import LeaderboardRecord, OrderRecord, SummaryRecord

MOOD_POINTS = {
    "happy": 3,
    "hyped": 4,
    "calm": 2,
    "sleepy": 1,
}


def summarize_orders(run_id: str, orders: list[OrderRecord]) -> SummaryRecord:
    totals: dict[str, int] = defaultdict(int)
    mood_scores: dict[str, int] = defaultdict(int)

    for row in orders:
        snack = row["snack"]
        qty = row["qty"]
        mood = row["mood"]

        totals[snack] += qty
        mood_scores[snack] += qty * MOOD_POINTS.get(mood, 0)

    leaderboard: list[LeaderboardRecord] = [
        {
            "snack": snack,
            "total_qty": totals[snack],
            "mood_score": mood_scores[snack],
        }
        for snack in totals
    ]
    leaderboard.sort(key=lambda item: (-item["total_qty"], item["snack"]))

    snack_of_the_day = leaderboard[0]["snack"] if leaderboard else None

    return {
        "run_id": run_id,
        "order_count": len(orders),
        "snack_of_the_day": snack_of_the_day,
        "leaderboard": leaderboard,
    }
