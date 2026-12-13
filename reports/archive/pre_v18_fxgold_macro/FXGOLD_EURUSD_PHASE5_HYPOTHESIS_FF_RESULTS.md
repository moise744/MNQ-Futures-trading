# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis FF Results: Housing Starts — Housing-Sector-Activity/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_FF_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — wrong-signed and weak in both blocks, an uninformative null throughout

## Gate 1 — Development block (2008-2021)

n=167 calendar months. Pearson correlation: `houst_growth` vs. forward monthly EUR/USD return.

r=+0.1037, p=0.1824 — **wrong-signed** (predicted negative), a mild lean but not significant.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=35 calendar months.

r=+0.2009, p=0.2471 — **wrong-signed** (predicted negative), a somewhat larger lean but likewise not
significant.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation and decision on further replication

**Unlike RSAFS (Hypothesis II/EE/FF) or even INDPRO (Hypothesis KK), which each showed at least one block
correctly signed with a genuine lean, HOUST is wrong-signed in both blocks here** — a consistently
uninformative (or mildly opposite-directioned) result throughout, with no encouraging shape to motivate further
investment. Housing starts' own well-known volatility (weather/seasonal noise even after seasonal adjustment)
may be diluting whatever genuine signal exists, or the discount-rate-channel mechanism tested here simply may
not apply cleanly to this specific sector measure.

**Given the consistently unremarkable result, further replication (USD/JPY or GBP/USD) is deliberately NOT
pursued** — matching this track's own standing discipline against spending further trials chasing a candidate
with no positive signal to follow up on (RESEARCH_RULES.md 0.21), and specifically protecting USD/JPY's own critically
scarce remaining budget (4 of 40) for a more compelling future candidate.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=32`. **EUR/USD variant budget: 32 of 40 used,
8 remaining.**
