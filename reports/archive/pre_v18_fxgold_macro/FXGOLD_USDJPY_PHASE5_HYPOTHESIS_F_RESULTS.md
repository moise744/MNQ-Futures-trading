# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis F Results: Broad Dollar Index (DTWEXBGS) Momentum/Persistence

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_F_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 correctly signed, a genuine near-miss; Gate 2 essentially null

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=3,327, r=+0.0453, p=0.0628 — correctly signed (predicted positive) and a genuine near-miss, just short of
α=0.05. Secondary horizons weaken with distance and are not significant: 5-day r=+0.0225, p=0.3640; 10-day
r=+0.0108, p=0.5968.

**Gate 1 FAILS** (by the frozen rule's own strict α=0.05 threshold — no exception made for a near-miss).

## Gate 2 — Validation block (2022-2024), reported for transparency

n=716, r=−0.0066, p=0.8608 — essentially zero, wrong-signed. Secondary horizons also flat/inconsistent (5-day
r=−0.0071, p=0.7984; 10-day r=+0.0104, p=0.8408).

**Gate 2 FAILS** (moot given Gate 1's failure, reported per this track's transparency standard).

## Interpretation — a genuinely different failure pattern from every prior USD/JPY hypothesis

**This is the FIRST USD/JPY hypothesis in this track that does NOT show the recurring "dev-fails/validation-
passes" pattern already flagged for A, D, and E** — here the relationship is, if anything, weakly present in
the larger, more representative development block and vanishes entirely in the (now independently confirmed,
`reports/FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`) statistically anomalous 2022-2024 window.
This is a useful negative-evidence data point for the standing track-wide caution itself: if 2022-2024's own
outlier status were mechanically inflating *every* USD-associated predictor's own validation-block correlation,
DTWEXBGS — arguably the single most directly USD-associated predictor tested in this track so far, being an
explicit dollar index — would be among the *most* likely candidates to show that inflation, not one of the
least. Its absence here is mild evidence against an indiscriminate mechanical-inflation story and mild evidence
for something more specific happening with the yield/oil/calendar predictors' own particular 2022-2024
behavior (rather than a blanket property of the window that touches any USD-correlated series equally) —
though this diagnostic-style comparison itself is not chased into a formal follow-up here (RESEARCH_RULES.md 0.7).

**On its own terms, a genuine near-miss worth naming honestly**: dollar-momentum persistence at the 1-day
horizon shows real, if statistically inconclusive, promise in the development block (p=0.0628, correctly
signed, weakening cleanly and monotonically at longer horizons — consistent with a genuine but short-lived
momentum effect rather than noise). This falls just short of this track's own pre-registered significance bar
and is reported as NOT SUPPORTED per that frozen rule, not softened. A modestly larger sample or a slightly
different (e.g., JPY-excluded dollar index, addressing the disclosed partial-circularity caveat from the
pre-registration) construction could plausibly sharpen this — named as a legitimate, separately-pre-registered
future candidate, not pursued in this same round.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=6`. **USD/JPY variant budget: 6 of 40 used, 34
remaining.**
