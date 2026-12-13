# H_S calibrated hybrid — live decision engine and parity tests (v22.431)

`engine/live_hs_hybrid.py` (`HSHybridEngine.on_daily_bar`), `tests/test_live_hs_hybrid_parity.py`,
`scripts/hs_hybrid_live_status.py`. Owner-directed (2026-09-23): make the H_S calibrated hybrid deployable.
H_S's entry signal and 2×ATR(14) initial stop are unmodified; hybrid = trailing stop (arm/trail 1.0×ATR) +
inverse-vol sizing + frozen extreme-vol skip (v22.423-426).

## Rules the engine implements (once per COMPLETED trading day)
1. Exits first: stop hit (low <= current stop → exit at stop) else time exit at the close of day 5.
2. Trailing: once running MFE >= 1×ATR, stop = max(stop, entry close, peak high − 1×ATR); never loosens.
3. Entry: close < prior day's VAL, >= 5 trading days after the previous raw signal (every raw signal consumes the gap,
   as in research); needs 141 days of history; skip if causal_vol >= 227.264 (frozen 90th pct of 2020 signals).
4. Size multiplier = 200.0024 / causal_vol (continuous). Whole contracts: `contracts_for(mult, base_contracts)`.

## Parity (8 tests, all pass)
- Frozen constants equal the values the research scripts derive (threshold 227.2644…, mean vol 200.0024…, ATR/gap/hold/arm/trail).
- Fed the same 1,556 daily rows one bar at a time, the engine reproduces the research trade list EXACTLY:
  114 trades, identical entry and exit dates, identical P&L (±$1e-6 each), total $41,574.66; every research-stopped trade is an engine stop exit.
- Live variant with no calibration blackout (first_trade_date=None): additionally trades 2020-H2 signals, and its 2021+ trades are identical to the research list.
- Synthetic unit tests: time exit, stop fill at stop price, MIN_GAP consumption, trailing ratchet never loosens, extreme-vol skip.

## Disclosed limits (engineering judgment, not evidence)
- Decision layer only: no costs, slippage, or order routing. Research fills entries/exits at the daily close and stops exactly at the stop
  price; live gaps through the stop and close-auction slippage will cost more. No cost-net evidence exists for this design.
- 200.0024 only rescales size uniformly (a constant, not an edge parameter); live sizing rounds to whole contracts, which the fractional
  backtest does not. Small base sizes will distort the inverse-vol weighting.
- The hybrid is recommended, not owner-adopted, and was never formally pre-registered (H_S predates the current variant-budget ledgers).
- Daily rows come from `build_corrected_ohlc_profile` (CME trading-date rollover, holiday merges, value-area). Feed only COMPLETED days.
- MNQ OHLCV ends 2025-12, so there is no live or 2026 out-of-sample record for this design yet; paper-trade before committing capital.
