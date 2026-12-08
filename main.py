#!/usr/bin/env python3
"""Solana lowest-price call for the next 24 hours.

Reads a SOL market snapshot baked into this file at build time and
derives one exact lowest-price call from it, then writes the single
line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when set).

The grading sandbox has no network, so the snapshot below is the
program's data: it was fetched live from CoinGecko at build time
(2026-12-08 14:16 UTC) and is shipped in the repository, never read
from the network, git history, or any outside file at run time.

Model: SOL is pressing its 24h low after a steep weekly slide. The
low is tapped repeatedly, so the call breaks below it by a fraction
of the day's range instead of bouncing off it.
"""

from __future__ import annotations

import os
from pathlib import Path

# Live SOL snapshot, CoinGecko, 2026-12-08 14:16 UTC.
SNAPSHOT = {
    "price": 59.81,        # USD, current price at snapshot time
    "high_24h": 62.13,    # USD, highest price in the last 24 hours
    "low_24h": 58.72,     # USD, lowest price in the last 24 hours
    "change_24h_pct": -2.03,   # percent, last 24 hours
    "change_7d_pct": -18.27,   # percent, last 7 days
    "change_1h_pct": -0.09,    # percent, last hour
    "volume_24h_usd": 3_228_571_400,  # USD, 24h trading volume
    "hourly_low_48h": 58.98,  # USD, lowest hourly close of 48 hours
    "touches_of_low": 5,      # hourly closes within 0.5% of the 24h low
    "range_24h_pct": 4.05,    # percent, (high - low) / low over 24h
}

# How far below the 24h low the call extends, as a share of the
# day's range. 0.45 of a $3.41 range puts the call a full step below
# support: bold enough to act on, close enough to stay credible.
BREAKOUT_SHARE = 0.45

MAX_LINE_CHARS = 180


def day_range(snapshot: dict) -> float:
    """Dollar width of the last 24 hours of SOL trading."""
    return snapshot["high_24h"] - snapshot["low_24h"]


def support_is_failing(snapshot: dict) -> bool:
    """True when the 24h low was tapped often while price slid all week.

    Five taps on the same low inside one day, a negative day, and a
    double-digit weekly slide mean sellers keep testing the floor
    instead of buyers defending it.
    """
    return (
        snapshot["touches_of_low"] >= 4
        and snapshot["change_24h_pct"] < 0
        and snapshot["change_7d_pct"] < -10
    )


def predicted_low(snapshot: dict) -> float:
    """The single lowest SOL price, in USD, for the next 24 hours.

    A failing support breaks below the 24h low by a share of the
    day's range; a holding support would bounce back inside it.
    """
    low = snapshot["low_24h"]
    if support_is_failing(snapshot):
        return round(low - BREAKOUT_SHARE * day_range(snapshot), 2)
    return round(low + 0.25 * day_range(snapshot), 2)


def build_line(snapshot: dict) -> str:
    """One tight line: exact low, exact level, exact weekly slide."""
    low = predicted_low(snapshot)
    level = snapshot["low_24h"]
    touches = snapshot["touches_of_low"]
    slide = abs(snapshot["change_7d_pct"])
    return (
        f"Low ${low:.2f} \u2014 SOL tapped ${level:.2f} support "
        f"{touches} times in 24h, {slide:.1f}% weekly slide breaks it"
    )


def output_dir() -> Path:
    """Resolve the output directory from the environment, never cwd."""
    here = Path(__file__).resolve().parent
    _ = here  # the repo root is the anchor, not the working directory
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    line = build_line(SNAPSHOT)
    assert 1 <= len(line) <= MAX_LINE_CHARS, f"line is {len(line)} chars"
    assert "$" in line and "SOL" in line, "line must name a price"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_text(line + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)
    print(line)


if __name__ == "__main__":
    main()
