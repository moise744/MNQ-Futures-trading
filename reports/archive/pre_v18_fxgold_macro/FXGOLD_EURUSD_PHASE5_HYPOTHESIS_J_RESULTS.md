# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis J Results: FOMC-vs-NFP Direct Magnitude Comparison

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_J_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block replicates USD/JPY-P's own strong result closely, but the validation-block relationship essentially vanishes

## Gate 1 — Development block (2008-2021)

111 FOMC meeting days, mean |2-day reaction| = 0.009247; 168 NFP release days, mean = 0.005996. Difference
(FOMC − NFP) = **+0.003251, p=0.0008**, CI=[+0.001364, +0.005491] entirely above zero — cleanly significant,
and **closely matching USD/JPY-P's own comparable dev-block result** (+0.003251 here vs. +0.003045 there, on
the identical 111 FOMC dates and a near-identical NFP-day count).

**Gate 1 PASSES.**

## Gate 2 — Validation block (2022-2024)

24 FOMC meeting days, mean |2-day reaction| = 0.007245; 33 NFP release days, mean = 0.007199. Difference =
**+0.000046, p=0.8888** — correctly signed but **essentially zero**, a materially different validation-block
outcome from USD/JPY-P's own (which showed a validation-block point estimate almost identical to its own
dev-block result, +0.003065). Here, EUR/USD's own FOMC and NFP days become statistically indistinguishable in
2022-2024.

**Gate 2 FAILS**, decisively. Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A genuinely informative contrast with USD/JPY-P**: both pairs show a strong, closely-matching, independently
significant dev-block effect (this track's own already-documented pattern from the FOMC meeting-tier family —
dev-block strength generalizing across pairs). But the two pairs diverge sharply in validation: USD/JPY's own
point estimate stayed essentially unchanged (+0.003045 → +0.003065), while EUR/USD's own collapsed toward zero
(+0.003251 → +0.000046). This is **not** the same "validation-block power limitation" story documented for
USD/JPY-P — EUR/USD's own validation sample size is comparable (57 combined qualifying days vs. USD/JPY's 57),
so this looks like a genuine cross-pair divergence in the underlying relationship during 2022-2024, not merely
reduced statistical power.

**A plausible, undecided explanation**: 2022-2024 was independently confirmed (`FXGOLD_USDJPY_PHASE10_2022_
2024_REGIME_CHARACTERIZATION.md`) to be an unusually anomalous window specifically for USD/JPY (93rd percentile
trend, 88th percentile volatility) — it is plausible that USD/JPY's own outsized 2022-2024 volatility (driven
by the BoJ's own dramatic policy divergence and yen-carry-trade dynamics during this period) mechanically kept
its FOMC/NFP magnitude gap wide throughout the period, while EUR/USD, without a comparable single dominant
driver, saw its own FOMC/NFP magnitude gap compress toward the ordinary-day baseline. This mirrors, in spirit,
the already-documented pattern where USD/JPY is repeatedly the outlier pair in this track's own 2022-2024-window
comparisons (the FOMC meeting-tier family's own standard-window replication, and the equity-selloff family's
own validation-block behavior). Not established with certainty and not chased into a same-round follow-up
(RESEARCH_RULES.md 0.7) — a GBP/USD replication of this same comparison is named as the natural next step to complete
a three-pair picture and further test this speculative USD/JPY-specific-outlier explanation.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=10`. **EUR/USD variant budget: 10 of 40 used, 30
remaining.**
