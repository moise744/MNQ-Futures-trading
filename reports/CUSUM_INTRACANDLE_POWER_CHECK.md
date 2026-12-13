# Power Follow-Up: Intra-Candle Timing on a High-Frequency Event (CUSUM Shock-Reversal)

**Not a pre-registered hypothesis test; does not reopen closed Hypothesis G.** Directly answers the power question the Hypothesis O intracandle follow-up left open (n=14, suggestive but far too thin to trust). Reuses the CUSUM shock detector already built and used, unchanged, for the closed Hypothesis G (same 2-std-of-1-minute-log-returns threshold, same reversal-side convention: bet against the shock's own direction) — a much higher-frequency event than a 5-minute RSI extreme, run through the identical CLOSE-vs-INTRABAR paired comparison.

## Method

Same construction as the O follow-up: signal timestamps mapped to the first 1-minute entry bar, restricted to 2020 (only year with MBO data) and roll-transition-excluded, real MBO trade-tape data gives each entry bar's intrabar sequence (CLOSE = bar close, raw prices; INTRABAR = bar's temporal midpoint trade price), forward markouts at 5/15/30/60 minutes from the raw 2020 OHLCV close series, paired difference (INTRABAR − CLOSE) per signal.

The CUSUM detector fires far more often than the RSI signal did (53,011 signals across 312 distinct 2020 days); loading all 312 MBO files was checked and found impractical (hours), so days were capped to a seeded random sample of 25 (seed=0), disclosed explicitly rather than silently truncated.

**Signals**: 170601 shock events in the full 2020-2023 window -> 53011 in 2020 -> 3776 after roll-transition exclusion and the 25-day sampling cap -> **3776 matched to a usable real MBO bar with a full horizon window**, across 25 distinct trading days.

**Horizon-invariance note** (same as the O follow-up): the paired difference is algebraically independent of horizon (`side × (close_entry_price − mid_price)`) — the four rows are the same single within-bar quantity, not independent confirmations.

## Results (points, MNQ; paired difference = INTRABAR − CLOSE, same signal)

| Horizon | CLOSE mean | INTRABAR mean | Paired diff mean | Paired diff p (n=3776, block=30) | Paired diff 95% CI | Sign test |
|---|---|---|---|---|---|---|
| 5m | +0.23 | -2.42 | -2.65 | 0.000 | [-2.89, -2.43] | 746/3675 (sign p=0.000) |
| 15m | +0.35 | -2.30 | -2.65 | 0.000 | [-2.89, -2.43] | 746/3675 (sign p=0.000) |
| 30m | +0.66 | -1.99 | -2.65 | 0.000 | [-2.89, -2.43] | 746/3675 (sign p=0.000) |
| 60m | +0.43 | -2.22 | -2.65 | 0.000 | [-2.89, -2.43] | 746/3675 (sign p=0.000) |

## Interpretation

With a properly powered sample (n=3776 vs. the O follow-up's n=14), the within-bar timing advantage does NOT replicate: mean paired difference -2.65pts, sign test 746/3675 (p=0.000). This suggests the O follow-up's suggestive result (n=14, sign test p=0.003) was very likely small-sample noise, not a genuine structural property of MNQ's intrabar price path — with roughly the statistical power the RSI signal lacked, the same within-bar timing advantage does not hold up. Combined with the first generic intracandle check's clear negative result, this is now three independent tests (generic momentum, RSI-conditioned n=14, and this higher-power shock-conditioned check) that together give a consistent, well-powered answer: entering inside a forming MNQ 1-minute candle does not show a real, exploitable timing edge in this project's own tick data.

## Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. Reuses an already-validated event detector (Hypothesis G's CUSUM shock, unchanged) rather than constructing a new one, so this is not a new conceptual variant under RESEARCH_RULES.md §0.19.