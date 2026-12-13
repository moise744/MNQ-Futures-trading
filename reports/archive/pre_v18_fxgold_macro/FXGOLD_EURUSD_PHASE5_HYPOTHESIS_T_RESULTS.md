# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis T Results: Turn-of-Month Effect

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_T_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — a clean, uninformative null on both gates, showing the OPPOSITE within-hypothesis sign-flip pattern from USD/JPY-M's own result

## Gate 1 — Development block (2008-2021)

Turn-of-month days: n=672, mean=+0.000040. Mid-month days: n=3,696, mean=−0.000075. **Difference
(turn-of-month − mid-month): +0.000115, p=0.6740** — **wrong-signed** (predicted negative) and far from
significance.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

Turn-of-month days: n=144, mean=−0.000407. Mid-month days: n=794, mean=−0.000044. **Difference
(turn-of-month − mid-month): −0.000363, p=0.4428** — correctly signed but not close to significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Closes a fresh coverage gap found via a re-audit of every pair's own tested-hypothesis list, conducted after
all previously-identified known gaps were closed in the prior round**: USD/JPY Hypothesis M tested this
day-of-month-position calendar effect (structurally distinct from Hypothesis E/S's own month-*identity*
seasonality test) and found a clean null with a genuine within-hypothesis sign flip — dev correctly signed but
weak (p=0.1680), validation wrong-signed, a near-miss (p=0.1492). EUR/USD had never been tested for this same
effect.

**EUR/USD's own result is a clean, uninformative null on both gates — but shows the exact opposite
within-hypothesis sign-flip pattern from USD/JPY-M's own**: EUR/USD leans wrong-signed on development
(p=0.6740, far from a near-miss, essentially flat) and correctly signed on validation (p=0.4428, also far from
significance), the mirror image of USD/JPY-M's own correctly-signed-dev/wrong-signed-validation shape. Neither
pair shows any real turn-of-month effect at any gate — this is a materially cleaner, more decisive null across
both pairs combined than either pair's own individual result alone might suggest, since the two pairs'
opposite-direction sign flips do not even agree with each other on which direction (if any) a genuine effect
might lean. A GBP/USD version is named as the natural next step to complete the 3-pair picture, not performed
this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=20`. **EUR/USD variant budget: 20 of 40 used, 20
remaining.**
