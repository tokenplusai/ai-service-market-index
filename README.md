# ai-service-market-index
Daily structured open-market pricing snapshots and analytics for AI subscription &amp; API services.
# AI Service Market Index

An open-data repository tracking daily aggregated market pricing and supply snapshots for mainstream AI subscriptions, API routing services, and developer agents.

## Repository Structure

* `data/daily_market_snapshot.json` — Daily structured snapshot aggregating multi-vendor listings (threshold: `>= 8` distinct active vendors per specification).
* `scripts/analyze_snapshot.py` — Lightweight Python 3 script (standard library only) for inspecting ecosystem coverage and price spreads.

## Data Schema Overview

Each daily snapshot in `data/daily_market_snapshot.json` includes:
* `snapshot_date` / `updated_at`: Snapshot generation date and UTC+8 timestamp.
* `threshold_min_shops`: Minimum distinct active vendors required for inclusion.
* `by_ecosystem`: Listings grouped by model ecosystem and API routing tier.
* `by_product_type`: Listings grouped by delivery format.
* `by_agent`: Listings grouped by developer agent ecosystems.

## Quick Start

```bash
python3 scripts/analyze_snapshot.py

Disclaimer
This repository provides structured statistical snapshots for market research and benchmarking purposes only. It does not offer any direct sales, brokerage, or transaction services.
