# Multivariate Search: Combining Every External Signal This Session Has Collected — Decisively Negative

**Not a pre-registered hypothesis test.** Owner-directed ("do all possible... find where unique edges might
appear, instead of relying on public strategies"). This is the centerpiece of that push: a genuine test of
whether a NONLINEAR/CONDITIONAL COMBINATION of already-individually-null signals carries joint information a
one-at-a-time test cannot see.

## 1. The question, and why the prior should be low

Every external signal collected this session has already failed alone: VIX level (wrong sign), SKEW (wrong
sign, unstable), COT leveraged funds (null), COT retail (null), COT asset manager (null, this round — §3
below), conditional overnight-return reversal (null). Interaction effects are not reducible to marginal
effects, so a genuine joint-information question is legitimate — but with every input already null
individually, a real signal emerging from the combination is a high bar, stated honestly in advance
(RESEARCH_RULES.md §0.7-style expectation-setting) rather than only after seeing results.

**Distinct from ML1/ML2** (already closed, zero signal): those used MNQ's own internal technical features
(momentum, volatility, liquidity/spread state). This uses external cross-market/positioning data entirely
absent from that feature set — non-overlapping feature families, not a re-run.

## 2. Method

Seven features, all external/cross-market: VIX trailing-252d percentile, SKEW trailing-252d percentile, COT
Leveraged Money / Retail / Asset Manager net-%-of-open-interest (each **publication-lag-adjusted**: CFTC's own
real ~3-business-day gap between the Tuesday data-as-of date and Friday publication, more careful than this
session's earlier, simpler COT correlation checks — appropriate here since this produces an actual predictive
score), day-of-week, month. Target: forward 5-day and 20-day MNQ return. Model: `RandomForestRegressor` (same
model class as ML1/ML2), purged/embargoed annual-expanding walk-forward CV
(`engine.features.purged_cv.generate_annual_expanding_folds`), MDA feature importance via permutation on
out-of-fold predictions.

**A real bug was caught and fixed before trusting this result**: the first pass left VIX/SKEW percentile
entirely NaN — a left-merge introduced date gaps (VIX/SKEW don't have a row for every MNQ trading day) that
poisoned every 252-day rolling window's completeness check. Fixed by computing percentiles on each source's own
clean, gap-free series first, then merging the results back — caught by inspecting the panel's NaN counts
before running the model, not assumed correct.

## 3. Side finding: COT Asset Manager positioning (a third, previously-untested participant category)

Before the multivariate model, the third available COT participant category (Asset Managers — real-money
institutional: pension funds, mutual funds, insurers, structurally distinct from Leveraged Money's CTA/hedge-
fund character) was checked on its own, the same two-framing (momentum + contrarian) discipline already applied
to Leveraged Money and Retail. **Clean null across both framings**: momentum (this-week-change predicts
next-week-return) r=-0.068, p=0.268; contrarian (positioning level predicts next-week-return) r=-0.055, p=0.371;
high-conviction weeks not significant (p=0.430, 41.8% continuation rate — below coin-flip). Positioning
extremes (top/bottom decile) show a suggestive contrarian-shaped pattern (extreme-long weeks average -38.77pts,
extreme-short weeks average +38.55pts) but this was not formally significance-tested and is not elevated beyond
a descriptive note — the third and final COT participant category tested this session, all three now null.

## 4. Multivariate model results

| Horizon | n (pooled OOF) | Correlation(pred, actual) | p | R² vs. naive mean |
|---|---|---|---|---|
| 5d | 474 | **-0.254** | **<0.0001** | **-0.61** |
| 20d | 461 | **-0.343** | **<0.0001** | **-2.32** |

**The model is not merely uninformative — it is significantly, substantially WORSE than just predicting the
historical mean return every time.** A negative R² vs. a naive baseline means the model's predictions actively
hurt accuracy; an R² of -2.32 at the 20-day horizon means the model's errors are over three times larger than
simply guessing the average.

MDA feature importances (average out-of-fold correlation drop when each feature is permuted) were small and
inconsistent in sign across the two horizons — no single feature shows a stable, meaningful contribution at
either horizon, consistent with there being no real signal for the model to have learned.

## 5. Interpretation

This is a textbook illustration of exactly the overfitting risk RESEARCH_RULES.md §0.5 warns about: with ~700 usable
rows, only 2-3 real out-of-fold test periods (2022, 2023; 2021 had too little training data given the VIX/SKEW
warmup period), and 7 features already individually shown to carry no information, a flexible model (200 trees)
finds *something* to fit in-sample — and because that something is noise, not signal, it generalizes worse than
chance out-of-sample. The negative R² is the model actively learning a spurious in-sample pattern that reverses
out-of-sample, not a neutral "no effect" result. This is a genuine, honest answer to "does combining these
signals reveal something hidden": no — and the specific way it fails (actively harmful, not just flat) is
itself informative about the limits of small-sample ML search on already-null inputs.

## 6. Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. Not carried forward.
This closes the multivariate-combination question for this specific feature set — a materially different
feature set (e.g., if the QQQ ETF flow data blocker is ever resolved) would be a new, separately-motivated
question, not a re-run of this one.
