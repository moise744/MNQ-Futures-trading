# Phase 5 — Hypothesis LLLLL Pre-Registration: Pre-Holiday Effect on MNQ

**Status: pre-registered, NOT YET TESTED. Written and frozen before any result is computed.** Per RESEARCH_RULES.md
0.7/0.20, nothing below may be changed after seeing output.

---

## 1. Mechanism and motivation

The **pre-holiday effect** is a well-documented, decades-old US equity-market seasonal anomaly: the trading
day immediately before a market holiday shows systematically higher average returns than an ordinary day —
plausibly reflecting reduced institutional participation/hedging flow, thinner order books amplifying any
residual buying pressure, and a modest, well-documented positioning bias ahead of reduced-liquidity sessions.
**This has never been tested on MNQ** — confirmed via a full log search (no hypothesis title or description
matches "pre-holiday" or "holiday effect"; the already-closed turn-of-month/quarter-end/day-of-week hypotheses
(H, BBB, OO, VV, XX, JJJJJ) are all genuinely distinct calendar constructs, none of which test this specific
last-trading-day-before-a-closure claim).

## 2. Construction, frozen before any result is seen

**Holiday detection — data-driven, not hand-maintained, for verifiability**: a trading day is flagged as a
"holiday/reduced-session day" if its own total 1-minute bar count (full 24-hour session, not RTH-only) falls
below 50% of that trading date's own trailing 20-day median bar count — a threshold chosen to reliably catch
both full closures and the ~13:00-18:00 ET CME holiday-Monday-style trading halts already independently
confirmed elsewhere in this project (`PHASE10_MONDAY_RTH_REPLAY_VALIDATION.md`), without needing to hand-list
every specific calendar holiday (and risk missing or mis-dating one). **Pre-holiday day**: the trading day
immediately preceding a flagged holiday/reduced-session day.

**Outcome, matching this project's own established RTH-component convention** (Hypotheses PP–JJJJJ): the
RTH-session return (`rth_close - rth_open`) on each identified pre-holiday day, compared against the same
materiality/significance bar already used throughout this family.

## 3. Sample, gates, decision rule

- **Dev block**: 2020-01-01 through 2023-12-31. **Validation block**: 2024-01-01 through 2024-12-31, touched
  only if Gate 1 passes.
- **Materiality floor**: 2.0pt (matching the UU/XX/JJJJJ family's own established RTH-component convention).
- **Gate 1 (dev)**: mean RTH-component return on pre-holiday days > 2.0pt AND `block_bootstrap_mean` p<0.05.
- **Gate 2 (validation)**: same two conditions, tested only if Gate 1 passes.
- **Decision**: SUPPORTED only if both gates pass.

## 4. Verification plan before trusting any real-data result

Synthetic boundary-case tests before running on real data: (a) the trailing-20-day-median bar-count threshold
correctly flags a synthetic thin day and does not flag a normal one; (b) the "pre-holiday" day is correctly
identified as the trading day immediately before a flagged day, not the flagged day itself; (c) two
consecutive flagged days (e.g., a holiday-adjacent low-liquidity stretch) do not silently double-count or
misassign the pre-holiday label; (d) cross-check the resulting flagged-day list against the 29 already-known,
independently-verified holiday-Monday dates (`monday_rth_holiday_trade_characterization.py`'s own output) —
every one of those 29 dates must appear in the flagged set, a genuine data-driven consistency check before
trusting the broader (all-weekday) detection logic.
