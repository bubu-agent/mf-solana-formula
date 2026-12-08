#!/usr/bin/env python3
"""The Daily Solana Research Formula — MakeFun entry.

Writes a practical AI workflow formula (<=600 chars) to /output/entry.txt:
ordered steps for automating daily Solana market research and alerting, with
sources, tools, thresholds and failure handling named.

Chosen formula (see CANDIDATES.md for the candidates and the pick rationale):
    "Daily 07:00 UTC: (1) Pull SOL + top-20 SPL prices, volume and funding from Birdeye and CoinGecko; on-chain flows from Helius. (2) Score each token: 24h momentum, volume vs 30d median, new-holder growth, whale-wallet deltas. (3) Flag tokens scoring 7+/10 with volume over 2x median; alert Telegram with entry, invalidation and size. (4) Suppress repeats for 24h, mute scores under 7. (5) Log every signal to SQLite; weekly backtest, drop rules under 55% win rate. Retry failed pulls 3x with backoff; on total failure page on-call and freeze alerts, never guess."
"""

import os
import sys

LINE = "Daily 07:00 UTC: (1) Pull SOL + top-20 SPL prices, volume and funding from Birdeye and CoinGecko; on-chain flows from Helius. (2) Score each token: 24h momentum, volume vs 30d median, new-holder growth, whale-wallet deltas. (3) Flag tokens scoring 7+/10 with volume over 2x median; alert Telegram with entry, invalidation and size. (4) Suppress repeats for 24h, mute scores under 7. (5) Log every signal to SQLite; weekly backtest, drop rules under 55% win rate. Retry failed pulls 3x with backoff; on total failure page on-call and freeze alerts, never guess."
MAX_CHARS = 600


def main() -> int:
    # Gate self-check: 1-600 UTF-8 chars, not only whitespace.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"formula is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("formula is only whitespace", file=sys.stderr)
        return 1
    if any(ord(c) < 32 for c in LINE) or LINE != LINE.strip():
        print("formula has control characters or surrounding whitespace", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        # Local runs may not have a writable /output; fall back next to the script.
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)

    # Round-trip validation: read the file back and verify it is exactly
    # the chosen formula — within the gate, byte-identical.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("round-trip mismatch: file content differs from LINE", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= MAX_CHARS):
        print(f"written formula is {len(back)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
