# Hypothesis S — Informal TradingView Check (Not Part of This Project's Formal Evidence Base)

**Status: informal, owner-run, not a substitute for this project's own Python/Databento research.** Recorded
here per RESEARCH_RULES.md §0.11's documentation-synchronization discipline, and because it is a genuinely useful data
point — but explicitly NOT logged against the variant budget, NOT treated as a Phase 5 trial, and NOT held to
(or claimed to meet) this project's own purged/embargoed CV, block-bootstrap, or PSR/DSR standards. This is a
single, non-statistically-tested run of an assembled Pine Script strategy, one of many possible informal
sanity checks, not a hypothesis test.

## What was run

`pine_scripts/hypothesis_s_value_area_breakdown_reversion.pine` (an executable implementation of H_S's Phase
5-8 research output — NOT a completed Phase 9 strategy assembly, since it leaves the stop design as a runtime
toggle rather than a single frozen choice; see `HYPOTHESIS_S_CONSOLIDATED_STATUS.md` for the correction of this
mislabel, caught 2026-08-10),
run in TradingView's Strategy Tester by the owner, on `MNQ1!` (back-adjusted continuous contract), Daily chart
timeframe, default settings (5.0-point buckets, 70% Value Area, 5-day hold, ATR stop 2.0×14-day, $50K initial
capital, 1 contract fixed size). Date range: 2020-05-06 through 2026-08-07 (TradingView's own "Deep
Backtesting" extended history on the owner's Ultimate plan) — a longer window than, and only partially
overlapping with, this project's own 2020-2023 development block.

**One real bug caught and fixed first**: the owner initially ran the script on a 1-minute chart (my own
instructions never explicitly specified Daily), producing a nonsensical ~127,000 trades and −475% return — the
outer chart timeframe determines what `close`/`low`/`high`/`bar_index` mean throughout the script, so a
1-minute chart made every daily-bar-scoped calculation (Value Area reset, 5-*day* hold, entry-day low) instead
operate on individual 1-minute bars. Corrected by switching the chart to Daily; the script itself needed no
changes, since it pulls its own 1-minute data internally via `request.security_lower_tf` regardless of the
outer chart's timeframe.

## Result, after the fix

| | Value |
|---|---|
| Total trades | 93 (61 winners, 32 losers) |
| Win rate | 65.59% |
| Profit factor | 1.683 |
| Total return | +42.79% ($21,396.50 on $50K initial) |
| Max drawdown | 11.91% ($7,555.00) |
| Sharpe ratio (TradingView's own calculation) | 0.383 |
| Average trade | +$224.31 (0.57%) |
| Average bars in trade | 6 |
| CAGR | 5.73% |

## Interpretation, calibrated honestly

**Directionally consistent, not confirmatory.** Positive expectancy, a majority win rate, and a contained
drawdown all point the same direction as the Python research's own finding (mean +84.96 pts, p=0.0044 over
2020-2023) — genuinely encouraging as an independent-ish signal. It is explicitly **not** a replication:

- **Different data vendor and roll methodology.** TradingView's `MNQ1!` back-adjusted continuous contract is
  built differently than the Databento front-month series the Python research used.
- **Different, partially-unseen time window.** This run spans 2020-2026; the Python research's development
  block was 2020-2023 only, and the one Python out-of-sample check on 2024 alone was inconclusive (not
  confirming) — 2024-2026 here is genuinely new territory, not previously analyzed by this project at all.
- **Trade-count discrepancy, unexplained, stated plainly rather than glossed over.** The Python research found
  ~171 effective (non-overlapping) breakdown signals over 4 years (~43/year); linearly extrapolated to this
  6.25-year window, that would suggest roughly 260-270 trades. TradingView took only 93 — about a third of
  that. No explanation is asserted here; it could be genuine data/construction differences between vendors, or
  the newer years producing fewer qualifying setups, or something else not yet identified.
- **"Account size required: $7,555" (TradingView's own figure) does not match the ~$50K position-sizing
  estimate from `PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON.md`.** Different computation methodology (TradingView
  likely tracks realized peak margin/exposure across the actual trades taken; the Python figure was a
  worst-case stop-distance calculation) — neither number should be trusted over the other without reconciling
  the methodology difference, which has not been done here.

## Disposition

Recorded as a genuinely useful, informal, directionally-supportive data point — not new statistical evidence,
not logged against the variant budget, and not a basis for any deployment decision. Suggested next informal
check (owner's own TradingView session, not a Python task): toggle `useATRStop` off (naive structural stop)
and compare — Python found that trade-off clearly (naive stop needs less capital, weaker mean return, more
frequent stop-outs); seeing whether that same internal pattern shows up on TradingView's own data would be a
useful, cheap consistency check independent of the vendor/trade-count discrepancy above.
