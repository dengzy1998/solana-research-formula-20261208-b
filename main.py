#!/usr/bin/env python3
"""The Daily Solana Research Formula — Route B (alert-discipline-first).

Writes one deterministic formula text to /output/entry.txt.
No inputs, no network, no randomness: every run is byte-identical.
"""

import os

ENTRY = """Daily Solana research: 06:00 UTC, then every 15 min.
1. Pull Birdeye (price, liquidity), Helius webhooks (flows), Solscan (new pairs).
2. Score: 24h volume >$500k, liquidity >$100k, holders +5% DoD, no rug flags. All four or no watchlist.
3. Alert via Telegram, ladder info->watch->alert. Alert only: volume >3x 7-day median or holders +10% in 1h.
4. Suppress: same token dedups 6h; 2h cooldown/alert; quiet 02:00-06:00 UTC unless price moves >20%.
5. Survive: Helius 429 -> backoff 60s, retry 3x, then page; missing data -> stale, never act; $5/day cost cap; kill switch halts alerts, pages."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
