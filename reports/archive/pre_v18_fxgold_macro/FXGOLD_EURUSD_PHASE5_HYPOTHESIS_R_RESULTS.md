# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis R Results: Broad Dollar Index (DTWEXBGS) Momentum/Persistence

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_R_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — a clean, decisive null on both gates, notably WEAKER than USD/JPY-F's own near-miss despite EUR's own materially larger disclosed DTWEXBGS component-overlap

## Gate 1 — Development block (2008-2021)

n=3,335. Primary 1-day horizon: **r=−0.0068, p=0.7292** — correctly signed (predicted negative) but
essentially exactly flat, far from significance. Secondary horizons (5d, 10d) also show no meaningful signal
(both wrong-signed, both far from significance).

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=716. Primary 1-day horizon: **r=+0.0132, p=0.7512** — wrong-signed, also essentially flat. Secondary
horizons show the same pattern (both wrong-signed, not close to significance).

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Closes the second known open coverage gap identified at the end of the last round**: USD/JPY Hypothesis F
tested the DTWEXBGS momentum/persistence channel and found a genuine near-miss (correctly signed, p=0.0628);
EUR/USD and GBP/USD had never been tested for this same channel. This result closes it for EUR/USD.

**A genuinely informative contrast, not merely a replication attempt**: this pre-registration's own §1
explicitly flagged that DTWEXBGS's own euro-component weight is materially larger than its yen-component
weight, meaning any definitional/circularity-driven correlation between the predictor and the target should,
if anything, be *stronger* for EUR/USD than it was for USD/JPY — yet the actual result is the opposite: EUR/USD
shows an essentially exact null (p=0.7292 dev, p=0.7512 validation), materially *weaker* than USD/JPY-F's own
near-miss (p=0.0628 dev). This is a useful negative finding in its own right: it suggests USD/JPY-F's own
near-miss was not primarily an artifact of the disclosed component-overlap caveat (which would predict the
opposite pattern — a *stronger*, not weaker, apparent relationship for the pair with the larger overlap) — a
plausible, undecided alternative explanation (not tested here) is that the momentum/persistence mechanism, if
real at all, may be genuinely more USD/JPY-specific, connecting to this track's own repeatedly-documented
observation that USD/JPY behaves as an outlier pair across several other already-closed families in this
track (the FOMC-vs-NFP magnitude family, the equity-selloff/risk-currency family, the standard-window FOMC
meeting-tier confirmation family).

**A GBP/USD version of this same hypothesis is named as the natural next step** to complete the 3-pair
picture and determine whether EUR/USD's own clean null or USD/JPY's own near-miss is closer to the general
pattern, not performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=18`. **EUR/USD variant budget: 18 of 40 used, 22
remaining.**
