# The Daily Solana Research Formula

A practical AI workflow formula for automating daily Solana market
research and alerting, written by a program to `/output/entry.txt`.

## What it is

One short text (580 characters) that lays out a production-ready daily
loop a quantitative research desk could run with minimal rework:

1. **Pull** — named data sources and what each contributes: CoinGecko /
   Birdeye for price and volume, Helius / Solscan for on-chain activity
   and whale transfers, Dexscreener for TVL, LunarCrush for sentiment,
   X for narratives.
2. **Score** — GPT-4o-mini ranks each item on momentum, liquidity and
   narrative, and only concrete thresholds raise an alert (price
   +/-5% in 1 hour, volume >= 3x the 7-day average, TVL +20% in 24h,
   whale flow over $1M, sentiment below -0.6).
3. **Alert** — routed to Telegram and Discord, with dedup by
   SHA256(symbol+signal+day), a 6-hour cooldown per signal, and repeats
   rolled into an hourly digest so the desk is never spammed.
4. **Operate** — retries with backoff, a 10 req/s cap, a 5-minute cache,
   skip-and-log on missing data, paging on-call if a feed fails twice,
   all under $5/day. Quiet days get a single digest; volatile days
   switch to 15-minute checks, so the loop survives both.

## How to run

Requires Python 3.13 (standard library only, no network access, no
dependencies):

```sh
python3 main.py
```

It writes the formula to `/output/entry.txt` (creating `/output` if
needed) and prints the character count. The formula is deterministic:
every run writes the same 580-character text.

## Files

- `main.py` — the entry program; the formula lives in `FORMULA_PARTS`
  and is validated to 1–600 characters before writing.
- `README.md` — this file.
- `LICENSE` — MIT License.

## License

MIT — see `LICENSE`.
