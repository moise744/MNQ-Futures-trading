# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis N Results: Equity-Selloff Carry-Unwind Barometer

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_N_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — correctly signed on both gates, but far short of significance on the development block

## Gate 1 — Development block (2020-2023)

Frozen threshold (10th percentile of dev-block MNQ daily returns): −0.015793. 125 qualifying extreme-selloff
days out of 1,242 total (10.1%, as expected). Mean forward USD/JPY 1-day return following a selloff day:
+0.000024; following an ordinary day: +0.000230. Difference = −0.000205, p=0.7792 — correctly signed (predicted
negative) but essentially indistinguishable from noise, CI=[−0.001476, +0.001010] comfortably contains zero.

**Gate 1 FAILS**, decisively — not a near-miss.

## Gate 2 — Validation block (2024), same frozen threshold

17 qualifying extreme-selloff days out of 311 total — a thin sample, exactly the power limitation disclosed in
advance (§4 of the pre-registration). Difference = −0.000475, p=0.1264 — correctly signed and a somewhat larger
point estimate than the development block's own, but still short of significance, and the CI
([−0.005881, +0.000746]) is wide, consistent with the small qualifying sample.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**The predicted direction holds in both blocks, but the effect is weak in development and only a genuine
near-miss (not a clean pass) in the thin validation sample.** Unlike Hypothesis L (extreme USD/JPY own-price-
move reversal, dev r=−0.2503 at a comparable n=44), this equity-selloff-conditioned construction shows a much
smaller point estimate on a comparable-magnitude dev-block sample (n=125) — the carry-unwind mechanism, as
operationalized here (a simple bottom-decile MNQ-return classifier with a 1-day-forward USD/JPY response), does
not show anywhere near the same strength as USD/JPY's own extreme-move-reversal signal. Two honest possible
readings, neither established by this single test: (1) the mechanism is genuinely weak or absent at this
daily/1-day-forward resolution, since real carry-unwind cascades (e.g. August 2024) are reported anecdotally as
same-day or multi-day events rather than cleanly lagged by exactly one trading day; or (2) MNQ, while a
reasonable broad-liquidity US-equity proxy, is an imperfect stand-in for the kind of large-cap/index-wide risk
event that actually triggers carry unwinding — a genuinely different equity benchmark (once a non-licensing-
restricted long-history source is found) might show a stronger relationship. Neither is chased into a follow-up
this round (RESEARCH_RULES.md 0.7) — a same-day contemporaneous (rather than forward-lagged) version, and/or a more
extreme threshold (e.g. bottom 2-3% rather than bottom decile, trading specificity for a cleaner "genuine
selloff" classification at the cost of further reduced power) are both named as legitimate, distinct future
candidates.

This is also the first hypothesis in this track to substitute this project's own archived MNQ 1-minute OHLCV
corpus for a genuine equity-index series, after FRED's own `SP500`/`DJIA` series were confirmed
licensing-restricted to a ~10-year rolling window (RESEARCH_RULES.md 0.18, checked directly this session) — disclosed
explicitly in the pre-registration §1/§4, not silently substituted. This substitution is data reuse only,
consistent with RESEARCH_RULES.md 0.11/0.12: no MNQ-track finding or conclusion was used as evidence for this
FX-track hypothesis, only MNQ's own already-owned, already-audited price series as an external predictor input.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=14`. **USD/JPY variant budget: 14 of 40 used, 26
remaining.**
