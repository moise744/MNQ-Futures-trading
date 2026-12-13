# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis A Results: 10-Year Treasury Yield Changes as a Leading Indicator for GBP/USD

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_A_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 wrong-signed, not significant; Gate 2 correctly signed but a near-miss, uncorroborated by secondary horizons

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=3,325, r=+0.0125, p=0.6024 — wrong-signed (predicted negative) and far from significant. Secondary horizons
are also wrong-signed and weak (5-day: r=+0.0339, p=0.1532; 10-day: r=+0.0194, p=0.3300).

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), reported for transparency

n=709, r=−0.0903, p=0.0864 — correctly signed, a near-miss but weaker than either of USD/JPY's own two clean
validation-block passes (A: p=0.0252, D: p=0.0008). Secondary horizons do not corroborate: 5-day wrong-signed
(r=+0.0101, p=0.8040), 10-day correctly signed but weak (r=−0.0284, p=0.4436).

**Gate 2 FAILS** (moot given Gate 1's failure, reported per this track's transparency standard).

## Interpretation

**GBP/USD's first hypothesis lands closest, among all three pairs tested so far, to EUR/USD-A's own failure
shape** (correctly-signed-but-underpowered dev result was EUR/USD-A's pattern; here dev is flatly wrong-signed,
a step further from support) — clearly distinct from USD/JPY-A's own decisive dev-fail/validation-pass split.
**This is the fourth of five FX-pair-and-yield-family tests now on record (USDJPY-A, EURUSD-A, GBPUSD-A, plus
USDJPY-B/EURUSD-B on the 2yr yield) — none has cleared Gate 1**, a genuinely consistent pattern across three
structurally different pairs suggesting the raw 10-year-yield-alone construction, at this 1-day-lag daily-return
resolution, does not carry robust forward-predictive content for any of the three major USD pairs tested,
independent of the specific counter-currency's own central bank or economic characteristics.

**Per the standing 2022-2024 caution stated in this pair's own Phase 2 audit**: Gate 2's own near-miss here is
weaker than USD/JPY's own two comparable results, offering no strong reason on its own to suspect a
GBP/USD-specific instance of the macro-anomalous-window pattern already confirmed for USD/JPY — but this has
not been formally checked via GBP/USD's own regime-characterization diagnostic, named here as a legitimate
future step, not performed in this round.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=1`. **GBP/USD variant budget: 1 of 40 used, 39
remaining.**
