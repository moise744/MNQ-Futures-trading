# Phase 5 — Hypothesis NN Pre-Registration: Overnight Gap-Fill Reversion

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, this hypothesis's
mechanism, construction, decision rule, and sample are fixed here before `scripts/phase5_hypothesis_nn_gap_fill_reversion.py`
is run. No parameter in this document may be changed after results are seen without the change becoming a new,
separately-logged variant (0.19).

## 1. Mechanism and named loser (RESEARCH_RULES.md 0.6)

MNQ's overnight/Globex session (roughly 18:00–09:30 ET) is thin-liquidity and disproportionately driven by
headline-reactive, forced, or algorithmic order flow relative to the RTH session (09:30–16:00 ET), which carries
the bulk of institutional participation and price-discovery depth. This can produce an overnight gap between the
prior day's RTH close and the next day's RTH open that overreacts relative to where informed, deep-liquidity
participants would actually value the instrument. When RTH liquidity returns at 09:30 ET, the named loser —
overnight participants whose flow pushed price further than the information genuinely warranted (retail,
headline-driven algos, forced overnight hedgers) — gets partially unwound by RTH market-making/arbitrage flow
restoring a more accurate price, producing a partial reversion of the gap early in the RTH session before the
day's own trend (if any) reasserts.

This is **explicitly distinct** from the already-closed "gap-magnitude → range" finding (`reports/` — session's
most robust non-H_S descriptive result, r=+0.36, magnitude-only, never elevated to a directional finding). That
result says bigger gaps precede bigger ranges; it makes no directional claim. This hypothesis makes a strictly
directional claim — the gap itself partially closes — which is a different, testable mechanism, not a
restatement of the closed one.

## 2. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 to 2023-12-31 (development block only — 2024
  validation and 2025 holdout untouched, per 0.8).
- **Trading-day construction**: identical corrected logic to Hypotheses KK/LL (Sunday-evening-sliver and the
  3 confirmed holiday-evening slivers merged forward into the following trading day; Good Friday and other
  genuinely thin-but-legitimate days left alone) — reused directly from
  `scripts/phase8_hypothesis_s_full_correction_retest.py`'s `HOLIDAY_MERGE_DATES`, not re-derived.
- **RTH window**: 09:30–16:00 ET.
- **`rth_open[d]`** = opening price of the first RTH bar on trading day `d`.
- **`rth_close[d]`** = closing price of the last RTH bar on trading day `d`.
- **`gap[d]`** = `rth_open[d] − rth_close[d-1]`, where `d-1` is the immediately preceding entry in the corrected
  trading-day sequence (not the preceding calendar day — this correctly skips weekends/holidays exactly as
  KK/LL do).
- **`price_60m[d]`** = closing price of the last RTH bar with NY time `< 10:30`, i.e. price roughly 60 minutes
  into the RTH session.
- **`target_return[d]`** = `price_60m[d] − rth_open[d]`.
- **`aligned_return[d]`** = `−sign(gap[d]) × target_return[d]`. Positive aligned return = the gap partially
  closed (reversion), consistent sign convention with this session's other directional hypotheses (CC–MM).
- **Inclusion filter**: `gap[d] != 0`, both `d` and `d-1` have ≥30 RTH bars, `price_60m[d]` exists (≥1 RTH bar
  before 10:30). No minimum gap-size filter on the primary test — see §4 for a pre-registered, descriptive-only
  secondary threshold check.

## 3. Statistical test

- Effective sample unit: one observation per trading day (already a non-overlapping "bet" — one gap, one
  60-minute-later measurement, no overlapping windows).
- `block_bootstrap_mean` on `aligned_return`, block_size=1, n_bootstrap=5000, seed=0 (identical to every prior
  trial this continuation).
- **Materiality floor**: 2.0 MNQ points (session standard).
- **Alpha**: 0.05, one-sided (positive mean = reversion).
- **Decision rule, fixed**: SUPPORTED iff `p < 0.05` AND `mean(aligned_return) > 2.0`. Otherwise NOT SUPPORTED.

## 4. Pre-registered secondary/descriptive checks (not part of the primary decision rule)

- **Threshold-artifact check (RESEARCH_RULES.md 0.7)**: report the same statistic restricted to `|gap| >= 10` points, to
  see whether the result is an artifact of small, noise-dominated gaps rather than genuine overnight
  overreaction. This is diagnostic only — it does not change the primary decision above, and is not itself a
  second hypothesis requiring its own pre-registration, consistent with how KK/LL reported year-by-year
  breakdowns descriptively.
- **Year-by-year breakdown**, descriptive, for regime awareness (consistent with every prior trial this
  session).

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Session dynamics / overnight-liquidity mechanisms have a natural timeframe of minutes to hours (the RESEARCH_RULES.md
0.16 table's "session dynamics" row) — a 60-minute post-open reversion window is squarely within that range, and
requires only the already-owned 1-minute OHLCV corpus. No new data source needed.

## 6. Variant budget

This is trial 68 of the 75-trial MNQ budget (12 remaining before this trial; 11 after). Will be logged via
`log_trial()` regardless of outcome, per standing practice.
