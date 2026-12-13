# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis X Results: US Presidential Election-Year Seasonality

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_X_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — a clean, decisive null on both gates, no evidence of the seed's own claimed election-year dollar-strength pattern on USD/JPY

## Gate 1 — Development block (2008-2021)

Election-year days: n=1,247 (4 distinct years: 2008, 2012, 2016, 2020), mean=−0.000135. Non-election-year
days: n=3,114, mean=+0.000063. **Difference (election − non-election): −0.000198, p=0.3908** — **wrong-signed**
(predicted positive) and not close to significance.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

Election-year days: n=314 (1 distinct year: 2024), mean=+0.000347. Non-election-year days: n=624,
mean=+0.000324. **Difference (election − non-election): +0.000022, p=0.9724** — correctly signed but
essentially exactly zero, on the disclosed small single-year sample.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A clean, decisive rejection on the well-powered development block** (n=1,247 qualifying election-year days
across four distinct election cycles — a materially larger, more genuinely informative sample than either of
this track's other two calendar hypotheses' own restricted-group sizes). USD/JPY shows no hint of the seed's
own claimed "dollar rallied in 9 of 11 election years" pattern — if anything, USD/JPY leans (weakly, non-
significantly) the *opposite* direction during election years in this sample. The validation block adds no
useful information either way (n=314, essentially exactly zero difference).

**This closes out the third and final calendar-dimension family tested on USD/JPY this session** (month-
identity: Hypothesis E; day-of-month-position: Hypothesis M; year-identity: Hypothesis X) — none of the three
distinct calendar constructions found support for their own respective seed claims on this pair, though the
month-identity family did surface a genuinely notable *reversed* pattern (dollar weakness, not strength, in
April) worth its own future dedicated test, disclosed but not chased in Hypothesis S's own results. This
year-identity result shows no comparable reversed signal — simply a clean null in both directions.

**A cross-pair replication (EUR/USD, GBP/USD) is named as the natural next step** to complete a 3-pair
picture for this specific calendar dimension, not performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=24`. **USD/JPY variant budget: 24 of 40 used, 16
remaining.**
