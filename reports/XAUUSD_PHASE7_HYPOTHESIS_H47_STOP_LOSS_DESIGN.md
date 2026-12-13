# XAU/USD Phase 7 — H47 Execution Layer: Does an Intraday Stop-Loss Improve the Result?

**Status: pre-registered, frozen before any result is computed.** Second Stage 2 execution-layer question for
the now-validated breakeven-inflation entry signal (H43→H47), following the holding-period result (1-day
confirmed optimal). No stop-loss has been tested for this candidate at all — the current construction holds
full exposure from entry close to exit close regardless of intraday drawdown. This tests whether adding one
helps or hurts, mirroring the MNQ track's own H_S stop-design research (naive stop found net-negative, ATR
stop found superior) — a genuine, undirected empirical question, not assumed in either direction per RESEARCH_RULES.md
0.1/0.2 ("the market/mechanism determines the stop... tested head-to-head, not assumed").

## 1. Construction, fixed in advance

- **Signal and holding period**: exactly H47's own frozen construction (`|breakeven_change| ≥ 0.0300`,
  direction = sign(breakeven_change)), 1-day hold — confirmed optimal by the prior execution-layer result.
- **Data**: full combined 2008-2022 period, matching the holding-period check's own scope. Reuses
  `resample(gold_df, "D")` requesting OHLC (not just close) — already-existing tooling, no new session-
  boundary infrastructure. **Approximation, disclosed in advance**: a day's own resampled LOW/HIGH is used as
  a proxy for the intraday price extremes during the position's holding window (close[i-1] to close[i]); this
  is not a precise minute-by-minute fill simulation, consistent with RESEARCH_RULES.md 0.4's own "state the
  approximation's uncertainty, don't pretend precision beyond what the data allows" standard.
- **Stop distance**: causal trailing-20-day realized volatility of daily gold returns (the same measure
  already computed for the vol-scaling diagnostic), evaluated at three multiples: 1.0x, 1.5x, 2.0x.
- **Stop mechanics**: for a long entry (trade_side=+1), the position is stopped out if that day's LOW ≤
  entry_close − (multiple × realized_vol); exit price = the stop level (not the day's close). For a short
  entry, the mirror condition on the day's HIGH. If the stop is not breached, exit at the day's close as
  before (the existing, already-tested construction).

## 2. What is reported

For each stop multiple: mean return, Sharpe ratio, and fraction of days stopped out, compared directly against
the no-stop baseline (H47's own existing construction, restated here for reference). No new
SUPPORTED/NOT SUPPORTED framing — a comparative execution-design question, exactly like the holding-period
check.

## 3. Variant budget

Not logged against the variant budget — Stage 2 execution-structure diagnostic on an already-validated
candidate, matching the H_S and holding-period precedents.
