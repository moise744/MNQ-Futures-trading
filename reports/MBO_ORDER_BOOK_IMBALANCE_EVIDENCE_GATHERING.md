# MBO Microstructure Track — Order-Book Depth Imbalance

**Status: NULL.** Resting bid-vs-ask depth imbalance across the top 5 price levels, sampled every 5 minutes through the RTH session, shows no meaningful relationship with forward returns at 5/15/30-minute horizons in either period. A genuinely new hypothesis family for this track (state-based resting liquidity, distinct from Hypothesis Family #1's trade flow and the H_S depth overlay's fill/cancel ratios at one specific level) — closed with a clean negative result.

Scripts: `scripts/mbo_order_book_imbalance_evidence_gathering.py`. Data: `reports/_mbo_cache/obi_bins_2020.csv` (1,001 snapshots, 13 days), `obi_results.csv`.

## 1. Construction

OBI = (top-5-level bid depth − top-5-level ask depth) / (bid depth + ask depth), sampled every 5 minutes, RTH-only, real `BookBuilder` reconstruction (`strict=False`). Both directions pre-registered with equal seriousness: BULLISH-PRESSURE (OBI>0 → price up) vs. WALL-ABOUT-TO-BREAK (OBI>0 → the resting bid wall itself gets swept, price down or no reliable move).

**A real bug caught on first contact with live data**: the self-test used a simplified mock (plain-int dict), but real `BookBuilder` output stores `PriceLevel` objects (own `.total_size` attribute) — the aggregation crashed the first time it touched real data, fixed to handle both before trusting anything.

**A real practical wall hit and disclosed**: 2026 MBO files were found to take roughly **35x longer** to fully reconstruct than 2020 files for this specific construction (~90 minutes per file vs. ~2.5 minutes) — almost certainly reflecting genuinely heavier message/mutation traffic in 2026. The original 13-day-per-period plan was not tractable at that rate; the 2020 half (already complete when this was discovered) was kept in full, and the 2026 half was reduced to 2 days, disclosed explicitly as a tractability cut, not a hidden shortcut.

## 2. Results

| period | horizon | n | corr(OBI, fwd) | p | LOW-OBI tercile mean | p | HIGH-OBI tercile mean | p |
|---|---|---|---|---|---|---|---|---|
| 2020 | 5m | 988 | +0.011 | 0.753 | +0.20 | 0.783 | −0.16 | 0.832 |
| 2020 | 15m | 962 | +0.032 | 0.347 | −1.13 | 0.452 | −0.14 | 0.901 |
| 2020 | 30m | 923 | −0.024 | 0.461 | −0.13 | 0.951 | −3.28 | 0.215 |
| 2026 | 5m | 152 | +0.015 | 0.909 | −1.00 | 0.388 | +0.11 | 0.947 |
| 2026 | 15m | 148 | +0.054 | 0.549 | **−6.89** | **0.021** | +0.82 | 0.847 |
| 2026 | 30m | 142 | −0.015 | 0.972 | −10.45 | 0.065 | −5.32 | 0.393 |

## 3. Interpretation

**2020, well-powered (n≈923–988), decisive null**: every correlation near zero, every tercile comparison non-significant.

**2026, genuinely small (n≈142–152, only 2 trading days behind it)**: mostly null too, with one nominally-significant cell (LOW-OBI/15m, p=0.021). This is not treated as a finding: it does not replicate in the far-better-powered 2020 data (2020's own LOW-OBI/15m cell: −1.13, p=0.452, nowhere close), it is one significant cell out of 18 tested across both periods (roughly what pure chance alone would produce at α=0.05), and it rests on only 2 days of data — exactly the kind of small-sample noise this project's own methodology exists to catch before it gets over-interpreted.

**No consistent, cross-period-replicated relationship found at any horizon.**

## 4. Classification

**NULL.** Resting order-book depth imbalance does not predict short-horizon MNQ direction in this construction. Closes this hypothesis family; a fourth clean negative alongside Hypothesis Family #1 (trade flow), the H_S depth overlay (fill/cancel ratio), and the range-exhaustion overlay (flow intensity during a pause) — every distinct way this track has tried to extract directional signal from real order-book/flow data has come back null, in contrast to D2N (a pure-OHLC candidate), which has passed every check run on it.

## 5. Limitations, disclosed

- 2026's own sample (2 days, n≈150) is far thinner than 2020's (13 days, n≈1000) — a genuine, disclosed data-coverage asymmetry driven by the confirmed per-file replay-cost difference between the two periods, not a methodological choice made to favor either outcome.
- Top-5-level depth is a standard, defensible choice (near-touch liquidity, not the whole book) but not the only reasonable one — a different depth window was not swept, to avoid a post-hoc search for one that shows something.
