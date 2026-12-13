# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis J Results: FOMC-vs-NFP Direct Magnitude Comparison

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_J_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block cleanly significant, and — unlike EUR/USD — the validation-block relationship strengthens rather than collapsing

## Gate 1 — Development block (2008-2021)

108 FOMC meeting days, mean |2-day reaction| = 0.008476; 166 NFP release days, mean = 0.005802. Difference
(FOMC − NFP) = **+0.002674, p=0.0004**, CI=[+0.001219, +0.004200] entirely above zero — cleanly significant,
the **strongest dev-block p-value of the three-pair family** (USD/JPY p=0.0016, EUR/USD p=0.0008, GBP/USD
p=0.0004).

**Gate 1 PASSES.**

## Gate 2 — Validation block (2022-2024)

24 FOMC meeting days, mean |2-day reaction| = 0.011688; 33 NFP release days, mean = 0.007694. Difference =
**+0.003994, p=0.1452** — correctly signed, and **larger than GBP/USD's own dev-block point estimate**
(+0.002674 → +0.003994), not a collapse. The wide CI ([−0.001349, +0.009475], reflecting the same n=57
combined qualifying-day sample size as the other two pairs) is what prevents Gate 2 from clearing significance,
not a weakening relationship.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation — completing the three-pair FOMC-vs-NFP family, and revising the speculative "USD/JPY is the outlier" reading

**A cross-pair comparison, now complete across all three pairs**:

| Pair | Dev diff | Dev p | Validation diff | Validation p | Validation vs. dev |
|---|---|---|---|---|---|
| USD/JPY (P) | +0.003045 | 0.0016 | +0.003065 | 0.2912 | essentially unchanged |
| EUR/USD (J) | +0.003251 | 0.0008 | +0.000046 | 0.8888 | collapses to ~zero |
| GBP/USD (J) | +0.002674 | 0.0004 | +0.003994 | 0.1452 | **strengthens** |

**This revises, rather than confirms, EUR/USD-J's own speculative "USD/JPY is the 2022-2024 outlier"
explanation.** If USD/JPY's own outsized 2022-2024 volatility (already independently confirmed as
statistically anomalous specifically for that pair) were the reason its own FOMC/NFP gap stayed wide while an
"ordinary" pair's own gap compressed, GBP/USD — which does not share USD/JPY's own BoJ-divergence/yen-carry
dynamics — would be expected to behave like EUR/USD in validation. **It does not**: GBP/USD's own validation
relationship is, if anything, the strongest of the three pairs, not the weakest. **The more accurate reading,
disclosed honestly rather than forcing the earlier explanation to fit**: two of three pairs (USD/JPY, GBP/USD)
show the FOMC/NFP magnitude gap persisting or strengthening into 2022-2024, while EUR/USD specifically shows a
collapse — making **EUR/USD, not USD/JPY, the outlier pair for this particular comparison**, the reverse of
what EUR/USD-J's own results speculated. No mechanistic explanation for why EUR/USD specifically would be the
exception is offered here (RESEARCH_RULES.md 0.7 — not chased into a same-round follow-up); this is recorded as an
open, genuinely puzzling cross-pair observation for a future session, not resolved.

**None of the three pairs' own individual dispositions change** — this is a cross-hypothesis synthesis
(RESEARCH_RULES.md 0.7), not a reopening of USD/JPY-P or EUR/USD-J. All three pairs remain formally NOT SUPPORTED under
their own frozen two-gate rules; the family-wide picture is disclosed as informative context, not elevated into
a new claim.

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=10`. **GBP/USD variant budget: 10 of 40 used, 30
remaining.**
