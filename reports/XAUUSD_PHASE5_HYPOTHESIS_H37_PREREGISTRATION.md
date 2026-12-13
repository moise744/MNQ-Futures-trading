# XAU/USD Phase 5 — Hypothesis H37 Pre-Registration: Weekly (Sunday Reopen) Gap Reversion

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/xauusd_phase5_h37_weekly_gap_reversion.py` is run.

## 1. Mechanism and named loser (RESEARCH_RULES.md 0.6)

XAU/USD's own corpus has exactly one true weekly closure, precisely characterized by this track's own Phase 2
audit: Friday 23:59 UTC → Sunday 00:00 UTC (24h01m, zero variance, 1,213/1,213 occurrences —
`XAUUSD_PHASE2_CORPUS_AUDIT_AND_SPLIT_DESIGN.md` §1.2). The Sunday reopen is thin-liquidity (broker/liquidity-
provider feeds resuming gradually, well before the London/NY sessions add real depth) and can overreact to any
information that accumulated during the weekend closure (geopolitical news, weekend central-bank commentary,
Monday-Asia-open positioning). Named loser: participants transacting at the thin Sunday reopen price (forced
hedgers, stop-triggered orders, headline-reactive flow) who get partially unwound once London/NY liquidity
returns and the market re-prices toward a more informationally efficient level.

**Genuinely different from any prior XAU/USD hypothesis on this track** — confirmed via review of the H1–H36
roster; no prior XAU/USD trial has tested the weekly reopen gap specifically (H9 tested turn-of-month, a
different calendar boundary; H1 tested spread-spike reversion, an intraday event, not the weekly closure).
**Explicitly distinct from MNQ's own already-tested weekend-gap and overnight-gap-fill candidates** (Template D's
weekend gap finding, and this session's own MNQ Hypothesis NN) — per RESEARCH_RULES.md §1's non-transfer principle, a
finding (or null) on MNQ carries no evidentiary weight for XAU/USD; this is tested fresh on its own data.

## 2. Construction, fixed in advance

- **Data**: XAU/USD 1-minute Dukascopy corpus, 2008-01-01 to 2018-12-31 (development block subset — consistent
  with this track's own established practice of preferring the post-2008 stable-liquidity era for
  liquidity-sensitive constructions, per the corpus's own documented flat-bar-percentage-by-era finding).
- **Week-boundary detection**: the gap between consecutive bar timestamps exceeding 90 minutes (robust,
  general detection, not a hard-coded weekday assumption — though this is already known from Phase 2's own audit
  to align exactly with Friday 23:59 UTC → Sunday 00:00 UTC).
- **`week_close`** = close price of the last bar before each detected gap.
- **`week_open`** = open price of the first bar after each detected gap (the Sunday reopen bar).
- **`gap`** = `week_open − week_close`.
- **`price_24h`** = open price of the bar closest to (Sunday-reopen timestamp + 24 hours), located via a
  nearest-timestamp (`asof`) lookup on the continuous minute index.
- **`target_return`** = `price_24h − week_open`.
- **`aligned_return`** = `−sign(gap) × target_return` (positive = the weekly gap partially closed within 24
  hours of reopening).
- **Inclusion filter**: `gap != 0`, both endpoints resolve to a valid bar.

## 3. Statistical test (two-gate structure, matching this track's own established H2/H31 convention)

- **Gate 1 (primary)**: `block_bootstrap_mean` on `aligned_return`, block_size=1, n_bootstrap=5000, seed=0.
  Decision: FALSIFIED if `p >= 0.05`; FALSIFIED (wrong-signed) if `p < 0.05` but mean `<= 0`; otherwise proceed
  to Gate 2.
- **Gate 2 (cost-net check)**: mean `aligned_return` compared against the mean worst-case round-trip spread
  cost (`engine/features/xauusd_cost_model.round_trip_spread_cost_points`, using the spread at the reopen and
  24h-later bars, `WORST_CASE_INFLATION = 1.0`, matching H31's own convention exactly). CATEGORY C if edge
  exceeds cost; CATEGORY B if it does not.

## 4. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Session/liquidity-transition mechanism, natural timeframe of hours (RESEARCH_RULES.md 0.16's "session dynamics" row).
No new data source needed — reuses the already-verified weekly gap structure directly.

## 5. Variant budget

XAU/USD trial 37 of the 50-trial budget (14 remaining before this trial; 13 after). Logged via `log_trial()`
regardless of outcome.
