# Solana's Lowest Price in the Next 24 Hours

[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/yappp4/solana-lowest-price-24h/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/yappp4/solana-lowest-price-24h/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

One line, one call: the lowest SOL price in USD for the next 24 hours,
with the reason it gets there. The program reads a live SOL market
snapshot baked into the repository at build time and derives a single
exact low from it — no range, no hedge, no maybe.

The call it writes right now:

> Low $57.19 — SOL tapped $58.72 support 5 times in 24h, 18.3% weekly slide breaks it

Why that number: SOL closed the snapshot at $59.81, down 2.03% on the
day and 18.27% on the week, pressing a $58.72 low it already tapped
five times in 24 hours. A floor tested that often while the week slides
that hard breaks instead of holding, so the call steps below it by
45% of the day's $3.41 range.


## How it works

`main.py` ships the snapshot as data (`SNAPSHOT`, fetched live from
CoinGecko at build time, 2026-12-08 14:16 UTC) and computes the call
deterministically from it:

1. `day_range()` — the dollar width of the last 24 hours ($62.13 high
   minus $58.72 low = $3.41).
2. `support_is_failing()` — true when the 24h low was tapped 4+ times
   while the day and the week both slid (5 taps, −2.03% day, −18.27%
   week here).
3. `predicted_low()` — a failing support breaks below the low by 45%
   of the day's range: $58.72 − 0.45 × $3.41 = **$57.19**.

The grading sandbox has no network, so the program never fetches
anything at run time: everything it needs is in this repository.

## Run it

```sh
python3 main.py
```

It prints the line and writes it to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR` when set). The line is 83 characters, one line,
UTF-8 — inside the competition's 1–180 character gate.

## Entry

- Competition: [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
- License: MIT
