# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis Y Results: Monthly Pivot "Magnet" Effect

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_Y_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — an essentially exact-zero clean null on both gates, no evidence of a monthly-pivot magnet effect on USD/JPY

## Gate 1 — Development block (2008-2021)

n=167 calendar months. Pearson r=−0.0111, p=0.8872 — **wrong-signed** (predicted positive) and essentially
indistinguishable from zero.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=35 calendar months. Pearson r=+0.0095, p=0.9566 — correctly signed but likewise essentially indistinguishable
from zero.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A clean, decisive null in both blocks** — the signed distance from the prior month's close to the newly
computed monthly pivot shows no detectable relationship with that month's own subsequent return on USD/JPY.
This is a genuinely different mechanism class from every other family tested on this track (a calendar-
anchored price level rather than a macro predictor or a pure calendar-classification test), and it fails as
decisively as any of this track's own cleanest daily-resolution nulls, despite the much smaller monthly-
resolution sample size disclosed in advance (n=167 development-block months, versus thousands of days for a
typical daily hypothesis).

**No evidence supports the seed's own "missed pivots act as magnetic future price targets" claim** on USD/JPY,
at least not in the specific directional-pull form tested here. This does not test the seed's own separate
"~85% same-month touch rate" claim (a different, untested claim about touch frequency rather than directional
pull) — a possible distinct future candidate, not pursued this round (RESEARCH_RULES.md 0.19).

**Cross-pair replication (EUR/USD, GBP/USD)** is named as the natural next step to determine whether this null
is USD/JPY-specific or a general property of the construction, not performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=25`. **USD/JPY variant budget: 25 of 40 used, 15
remaining.**
