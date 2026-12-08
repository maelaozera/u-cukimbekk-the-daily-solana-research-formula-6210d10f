#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt.

Deterministic, no network access, standard library only.
"""

import os
from pathlib import Path

FORMULA_PARTS = [
    "Daily Solana loop, 07:00 UTC + 4h checks.",
    "1) Pull: CoinGecko/Birdeye price+volume; Helius/Solscan tx count, "
    "whales >$100k; Dexscreener TVL; "
    "LunarCrush sentiment; X narratives.",
    "2) GPT-4o-mini scores momentum/liquidity/narrative 0-100; alert "
    "on price +/-5%/1h, volume >=3x 7d avg, TVL +20%/24h, whale "
    "flow >$1M, or sentiment <-0.6.",
    "3) Telegram + Discord alerts; dedup SHA256(symbol+signal+day), "
    "6h cooldown, repeats hourly.",
    "4) Ops: 3 retries, backoff, 10 req/s, 5-min cache, "
    "skip+log gaps, page on-call if a feed fails twice; <$5/day. "
    "Quiet day: digest; volatile day: 15-min checks.",
]

FORMULA = " ".join(FORMULA_PARTS)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    text = FORMULA.strip()
    if not 1 <= len(text) <= 600:
        raise ValueError(
            f"formula must be 1-600 characters, got {len(text)}"
        )
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")


if __name__ == "__main__":
    main()
