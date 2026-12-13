# XAU/USD Phase 5 — Hypothesis H43 Pre-Registration: Breakeven Inflation Rate Changes vs. Gold Forward Returns

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/xauusd_phase5_h43_breakeven_inflation.py` is run.

## 1. Novelty check

Full-text search confirms "breakeven inflation" and "inflation expectations" have only appeared as narrative
mechanism language in H5 (nominal curve slope) and H24 (oil→gold) — neither test used the market's own directly
observable breakeven inflation rate as its own construction. This hypothesis isolates it directly: **breakeven
inflation** = 10-year nominal Treasury yield (DGS10) − 10-year real/TIPS yield (DFII10), both already downloaded
(`data/external_macro/fred_dgs10.csv`, `fred_dfii10.csv` — no new data acquisition), computed directly rather
than fetching FRED's own pre-computed T10YIE series, so provenance traces to data this project has already
verified.

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6), and why this is distinct from H5/H6

- **H5 (nominal curve slope, 10yr−3mo)**: a recession-probability/regime signal.
- **H6 (real yield level/sensitivity)**: a discount-rate channel.
- **H43 (this hypothesis, breakeven inflation CHANGE)**: isolates the market's own **inflation-expectations**
  component specifically — gold's single most classically-cited fundamental driver (the inflation-hedge
  narrative), never tested directly on its own terms on this track. Rising breakeven inflation (the market
  pricing in more future inflation) is predicted to raise gold demand as an inflation hedge — a **positive**
  correlation predicted, directionally gated from the start (applying the H4 lesson). Named loser: participants
  who do not immediately reprice gold's inflation-hedge demand as the market's own inflation expectations shift,
  arbitraged by inflation-aware macro participants.

## 3. Construction, fixed in advance

- **Data**: XAU/USD 1-minute Dukascopy corpus, 2008-01-01 to 2018-12-31 (this track's established dev-block
  convention, matching H5/H6/H24's own sample window).
- **`breakeven[t]`** = `DGS10[t] − DFII10[t]` (both already-owned FRED series, merged on date).
- **`breakeven_change[t]`** = `breakeven[t] − breakeven[t-1]`.
- **`fwd_ret[t]`** = `gold_close[t+1] − gold_close[t]` (1-day forward, matching this track's own standard daily
  macro-correlation horizon, e.g. H8/H24).
- **Predicted sign: POSITIVE**, gated from the start (H4 lesson).

## 4. Statistical test (two-gate structure, matching this track's own established H8/H24 convention)

- **Gate 1 (primary)**: `block_bootstrap_correlation(breakeven_change, fwd_ret)`, block_size=1, n_bootstrap=5000,
  seed=0. FALSIFIED if `p >= 0.05`; FALSIFIED (wrong-signed) if `p < 0.05` but correlation `<= 0`.
- **Gate 2 (cost-net, only if Gate 1 passes)**: implied trading rule (`trade_side = sign(breakeven_change)`),
  tested via `block_bootstrap_mean`, compared against mean worst-case round-trip spread cost
  (`round_trip_spread_cost_points`, `WORST_CASE_INFLATION = 1.0`). CATEGORY C if edge exceeds cost; CATEGORY B
  if not.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Macro/fundamental-valuation mechanism, daily horizon — matches RESEARCH_RULES.md 0.16's own "fundamental valuation" row
(weeks to years) at its own shortest, most literal reading (a daily repricing test of a slower-moving
fundamental driver), consistent with how H5/H6/H24 already treat this timeframe question for this track.

## 6. Variant budget

XAU/USD trial 43 of the 50-trial budget (8 remaining before this trial; 7 after). Logged via `log_trial()`
regardless of outcome.
