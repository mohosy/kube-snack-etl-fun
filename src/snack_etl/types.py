from __future__ import annotations

from typing import TypedDict


class OrderRecord(TypedDict):
    order_id: str
    station: str
    snack: str
    qty: int
    mood: str
    ts_utc: str


class LeaderboardRecord(TypedDict):
    snack: str
    total_qty: int
    mood_score: int


class SummaryRecord(TypedDict):
    run_id: str
    order_count: int
    snack_of_the_day: str | None
    leaderboard: list[LeaderboardRecord]
