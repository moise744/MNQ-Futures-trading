# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis X Results: Monthly Pivot "Magnet" Effect

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_X_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — wrong-signed and weak on both gates, completing a genuine three-way divergence across the family

## Gate 1 — Development block (2008-2021)

n=167 calendar months. Pearson r=−0.0367, p=0.6377 — **wrong-signed** (predicted positive) and weak.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=35 calendar months. Pearson r=−0.0925, p=0.5972 — **wrong-signed**, a somewhat larger magnitude than
development but still far from significant.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED.**

## Interpretation

**Completes the monthly-pivot-magnet family with a genuine three-way divergence, no two pairs sharing the same
shape** — matching this track's own now-recurring pattern for calendar/technical-level candidates (already
documented for yield-curve slope and election-year seasonality):

- **USD/JPY-Y**: wrong-signed on development (r=−0.0111, p=0.8872), correctly signed but essentially exactly
  zero on validation (r=+0.0095, p=0.9566).
- **EUR/USD-X**: correctly signed on both gates but far from significance throughout (dev r=+0.0212, p=0.7860;
  validation r=+0.0370, p=0.8327).
- **GBP/USD-X**: wrong-signed on both gates, weak throughout (dev r=−0.0367, p=0.6377; validation r=−0.0925,
  p=0.5972).

**No pair shows anything resembling a real monthly-pivot magnet effect** — none of the six gates across the
three pairs comes remotely close to significance, and the point estimates themselves scatter both in sign and
magnitude with no discernible cross-pair pattern. This closes the monthly-pivot-magnet family across all three
pairs — none supported, a clean and decisive rejection of the seed's own directional-pull claim as tested here.
The seed's own separate "~85% same-month touch rate" claim (touch frequency, not directional pull) remains
untested and is named as a distinct future candidate (RESEARCH_RULES.md 0.19), not pursued this round.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=24`. **GBP/USD variant budget: 24 of 40 used, 16
remaining.**
