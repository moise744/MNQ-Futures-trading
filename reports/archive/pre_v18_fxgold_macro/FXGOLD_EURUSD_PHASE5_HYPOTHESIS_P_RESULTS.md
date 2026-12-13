# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis P Results: CFTC Positioning Flow (Trend-Confirmation)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_P_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — correctly signed at both gates, but weak throughout; a materially cleaner (if uninformative) result than the same transformation on USD/JPY

## Gate 1 — Development block (2011-2021)

n=546. **r=−0.0524, p=0.2092** — correctly signed (predicted negative) but far from significance.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=157. **r=−0.0024, p=0.9768** — correctly signed but essentially exactly zero.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**Closes the third genuine coverage gap found this session via the pair-audit technique**: USD/JPY-V tested
the CFTC positioning FLOW (week-over-week change) transformation; EUR/USD and GBP/USD had only ever been
tested for the LEVEL/extremity transformation (Hypotheses D on both). This result closes EUR/USD's own version
of the flow test.

**A clean, uninformative null, correctly signed in both blocks but never remotely close to significance** — a
materially different shape from USD/JPY-V's own result (also NOT SUPPORTED, but with more scattered signs
across horizons — this project's own topic-memory record notes USD/JPY-V as "weak in both directions," while
EUR/USD-P is weak but consistently in the predicted direction). Combined with the already-closed level/flow
picture for USD/JPY (neither transformation shows a real 1-week predictive relationship), EUR/USD's own flow
result extends the same conclusion to a second pair: **ordinary week-to-week CFTC positioning changes do not
appear to carry genuine 1-week forward-return information for either pair tested so far**, for either the
contrarian (level) or trend-confirming (flow) framing.

**Contrasted with the already-documented 3-way heterogeneity in the LEVEL transformation** (Hypotheses G/D/D —
no two pairs shared the same result shape: USD/JPY a clean null, EUR/USD a significant-but-wrong-signed
continuation effect, GBP/USD a weak-to-moderate signal in the theory's own predicted direction), the FLOW
transformation's first two data points (USD/JPY, EUR/USD) both land in the same "correctly-signed-but-weak,
uninformative" bucket — a genuinely different early pattern from the level family's own sharp divergence,
though only two of three pairs have been tested so far. A GBP/USD version of this same flow hypothesis is
named as the natural next step to complete this replication and determine whether the flow transformation
shows the level transformation's own heterogeneity or a more uniform null — not performed this round (RESEARCH_RULES.md
0.19).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=16`. **EUR/USD variant budget: 16 of 40 used, 24
remaining.**
