# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis G Results: CFTC Leveraged-Fund Positioning Extremity (Contrarian Squeeze/Reversal Channel)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_G_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — a clean, decisive null on both gates

## Gate 1 — Development block (2011-01-01 to 2021-12-31), one-week horizon

n=547 weekly observations, r=+0.0027, p=0.9300 — correctly signed (predicted positive) but essentially exactly
zero. No meaningful relationship detected between crowded leveraged-fund positioning (52-week rolling z-score)
and the following week's USD/JPY return.

**Gate 1 FAILS**, decisively — not a near-miss.

## Gate 2 — Validation block (2022-01-01 to 2024-12-31), reported for transparency

n=157 weekly observations, r=+0.0337, p=0.6756 — correctly signed, weak, not significant. Consistent with
Gate 1's own null — no meaningful strengthening or contradiction in the validation block.

**Gate 2 FAILS.**

## Interpretation

**The first CFTC/COT-based hypothesis tested in this track finds no evidence of a contrarian
crowded-positioning effect at the one-week horizon** for USD/JPY. This is a clean, well-powered null (547
weekly observations spanning 11 years, including multiple genuine positioning extremes across several distinct
market regimes) rather than an inconclusive or underpowered result — the point estimate itself sits almost
exactly at zero in the development block.

**Consistent, not contradictory, treatment relative to this track's own already-tested VIX/risk-sentiment
hypotheses**: this null does not contradict the seed corpus's own broader positioning-related claims (e.g. the
specific August-2024 yen-carry-unwind episode, or the specific "bearish yen bets at the highest level since
2007" observation the seed itself was built around) — a single, narrow-window historical episode being real and
notable is fully compatible with the *general*, always-on relationship (any week's positioning extremity
predicting that week's own forward return) being weak or absent on average. This distinction — a genuine,
memorable historical episode vs. a reliable, repeatable statistical regularity — is exactly the kind of gap
this project's own falsification-first discipline exists to check, and this result is a clean instance of that
check coming back negative for the general case.

**A plausible, undecided explanation, offered but not tested here** (RESEARCH_RULES.md 0.7): the effect may exist only
at genuine positioning *extremes* (e.g., beyond ±2 standard deviations) rather than as a continuous linear
relationship across the full range of z-scores — this linear-correlation design would dilute a real
extreme-only effect with the large mass of non-extreme, uninformative weeks. A future hypothesis restricted to
the tail of the z-score distribution (e.g., only weeks with |z| > 2) would be a genuinely distinct, separately
pre-registered construction, not a re-specification of this one, and is named here as a legitimate next step.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=7`. **USD/JPY variant budget: 7 of 40 used, 33
remaining.**
