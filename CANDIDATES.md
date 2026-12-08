# The Daily Solana Research Formula — candidates

Judge rewards: a practical AI workflow formula for daily Solana research and
alerting as ordered steps — named sources/tools, a daily loop (when, what,
trigger, then what), alert design (what, thresholds, routing, suppression),
and real-world behaviour (rate limits, cost, missing data, retries, safe
failure).

## Candidates

1. **PICK (560 chars):** "Daily 07:00 UTC: (1) Pull SOL + top-20 SPL prices, volume and funding from Birdeye and CoinGecko; on-chain flows from Helius. (2) Score each token: 24h momentum, volume vs 30d median, new-holder growth, whale-wallet deltas. (3) Flag tokens scoring 7+/10 with volume over 2x median; alert Telegram with entry, invalidation and size. (4) Suppress repeats for 24h, mute scores under 7. (5) Log every signal to SQLite; weekly backtest, drop rules under 55% win rate. Retry failed pulls 3x with backoff; on total failure page on-call and freeze alerts, never guess."
2. (196) "Each morning: pull SOL prices and volumes from Birdeye, score tokens on momentum and volume spikes, alert Telegram on scores above 7, suppress repeats, log everything, backtest weekly."
3. (598) "Daily 07:00 UTC: (1) Pull SOL + top-20 SPL prices, volume, funding and open interest from Birdeye, CoinGecko and Jupiter; wallet flows and new mints from Helius and Dexscreener. (2) Score each token 0-10 on 24h momentum, volume vs 30d median, new-holder growth and whale deltas. (3) Alert Telegram when a token scores 7+ with volume over 2x median, with entry, invalidation and size; route 9+ scores to a priority channel. (4) Suppress repeats 24h and mute scores under 7. (5) Log all signals to SQLite; weekly backtest, retire rules under 55% win rate. Retry failed pulls 3x with backoff; on total failure page on-call and freeze alerts."

## Why #1

#1 names every source and tool and says what each contributes (Birdeye +
CoinGecko for market data, Helius for on-chain flows), runs an ordered
daily loop with a fixed time, scores with explicit signals, alerts with a
numeric threshold (7+/10, 2x median) plus routing (Telegram) plus
suppression (24h repeat mute), and closes with logging, a weekly backtest
with a retirement rule, retries with backoff and a fail-safe-loud rule
("never guess"). #2 names no thresholds, no failure handling; #3 adds a
priority channel but spends its last words repeating the retry rule.
