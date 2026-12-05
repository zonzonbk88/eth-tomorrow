#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast to /output/entry.txt.
Gate: UTF-8 text, 1-600 chars, not only whitespace.
Grounded 2026-12-05 ~23:00 +07: ETH ~$1,300 (CoinGlass $1,307.3;
Finnhub/Binance $1,289.05), day low $1,243.2, open $1,414.4.
"""

import os

ENTRY = (
    "Call: ETH trades up to $1,420 tomorrow, from ~$1,300 tonight.\n"
    "Thesis: yesterday's $3.76B liquidation cascade flushed leveraged longs "
    "and the $1,243 low held twice intraday - forced selling is exhausted "
    "while spot demand stepped in at the lowest print since January 2023. "
    "Shorts piled in on the break and now sit crowded below $1,300; a hold "
    "above $1,243 forces them to cover, and the first magnet is the "
    "$1,414 open.\n"
    "Wrong if: ETH closes the day below $1,243. A close under that low "
    "means the flush found real spot supply, not just liquidations, and "
    "the bounce thesis fails."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry is {len(text)} chars, gate is 1-600"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
