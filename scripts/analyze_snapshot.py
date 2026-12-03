#!/usr/bin/env python3
"""Summarize daily AI service market snapshots from data/daily_market_snapshot.json."""

import json
from pathlib import Path

SNAPSHOT_PATH = Path(__file__).resolve().parent.parent / "data" / "daily_market_snapshot.json"


def main() -> None:
    if not SNAPSHOT_PATH.exists():
        print(f"Snapshot file not found: {SNAPSHOT_PATH}")
        return

    with SNAPSHOT_PATH.open("r", encoding="utf-8") as f:
        data = json.load(f)

    summary = data.get("summary", {})
    print(f"Snapshot Date : {data.get('snapshot_date')} ({data.get('updated_at')})")
    print(f"Threshold     : >= {data.get('threshold_min_shops')} distinct shops")
    print(f"Total Groups  : {summary.get('total_groups', 0)}")
    print(f"Active Offers : {summary.get('total_active_offers', 0)}")
    print("-" * 56)

    print("\n[By Ecosystem]")
    for eco in data.get("by_ecosystem", []):
        items = eco.get("items", [])
        if not items:
            continue
        low = min(item["min_price_cny"] for item in items)
        high = max(item["max_price_cny"] for item in items)
        print(f"- {eco['name']}: {eco['group_count']} groups | Range: CNY {low:.2f} ~ {high:.2f}")

    print("\n[By Agent]")
    for agent in data.get("by_agent", []):
        print(
            f"- {agent['name']}: {agent['group_count']} groups | "
            f"Lowest: CNY {agent.get('min_price_cny', 0):.2f}"
        )


if __name__ == "__main__":
    main()
