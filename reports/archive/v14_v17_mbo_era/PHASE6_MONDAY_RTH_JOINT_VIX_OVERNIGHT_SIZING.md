# Stage 2 Engineering — Monday-RTH: Joint VIX + Overnight-Range-Conditioned Position Sizing

**Status: budget-free Stage 2 engineering (RESEARCH_RULES.md 0.14) on an already-validated mechanism
(Monday-RTH, 2025-holdout-confirmed). Not a new Stage 1 hypothesis, not logged against the MNQ variant
budget (170/175 used, 5 remaining, unaffected).**

## Motivation

This project's own disclosed track record: three prior VIX-ONLY sizing/stop-width engineering attempts
(one on Monday-RTH, two on H_S) all found encouraging point estimates but no statistically significant
benefit. All three used Hypothesis XXXX's own single-predictor VIX forecast (dev R²=0.167). Hypothesis
OOOOOO's own newly-validated joint forecast (VIX + MNQ's own overnight/Globex range) is materially
stronger — dev R²=0.346, validation R²=0.360, both predictors independently significant in every one of 5
years checked (`PHASE10_HYPOTHESIS_OOOOOO_YEAR_BREAKDOWN.md`). This tests whether a genuinely stronger
forecast succeeds where the weaker one failed, rather than assuming success.

## Method

Reused Monday-RTH V3's own frozen entry/exit/stop logic unchanged. Reused Hypothesis OOOOOO's own dev-
block regression, refit here as a consistency check (confirmed exact match to the already-published
coefficients: VIX +22.0073, overnight +54.3219 — no re-tuning). Size multiplier = target range (dev-block
mean actual RTH range, 224.48pt) divided by the joint model's own predicted range for that Monday, clipped
to [0.25, 4.0] as a disclosed practical safeguard. Significance tests run in the same pass, per this
project's own established H_S-family precedent (`block_bootstrap_mean` on the paired per-trade difference
series, plus a custom paired-index Sharpe-ratio bootstrap).

## Result

| Metric | Original (1x) | Joint-scaled |
|---|---|---|
| Mean net pts/trade | 5.770 | 8.017 |
| Sharpe (mean/std) | 0.0641 | 0.0840 |
| Total net pts | 1,482.83 | 2,060.45 |
| Max drawdown | −1,179.44 | −966.52 |
| Win rate | 34.6% | 34.6% |

Size multiplier: mean=1.091, range [0.275, 1.866] — all 257 trades matched to both predictors.

**Significance tests**: paired mean-P&L improvement +2.2475pt/trade, 95% CI=[−2.03,+6.02], **p=0.2792**;
paired Sharpe-ratio difference +0.0202, 95% CI=[−0.018,+0.055], **p=0.2808**. **Neither clears this
project's own α=0.05 bar.**

## Interpretation

**A genuinely stronger forecast still does not translate into a statistically confirmed sizing
improvement, despite every point estimate moving in the favorable direction** (higher mean, higher
Sharpe, higher total, smaller drawdown, unchanged win rate). This is disclosed honestly, not glossed
over: the underlying volatility-forecasting relationship being materially more explanatory (R²≈0.35 vs.
≈0.17) did not resolve the difficulty this specific translation step has consistently shown across all
four attempts on this project's own track record now (this one plus the three prior VIX-only attempts).

**One genuinely informative contrast worth noting, not overstated**: the prior VIX-only Monday-RTH
attempt found a larger Sharpe *point estimate* improvement (0.0641→0.1258, nearly doubling) but a much
weaker total-P&L-improvement signal (that test's own p-value was close to 0.95, essentially no signal at
all). This joint-model attempt shows a smaller Sharpe improvement in absolute terms but a more internally
consistent picture across both tests (p=0.28 for both) — plausibly reflecting that the joint model's own
better-calibrated forecast produces steadier, more evenly-distributed sizing adjustments rather than a
few large swings driving the earlier result. This is offered as a plausible, undecided observation, not a
established finding — a formal comparison of the two multiplier distributions' own shapes is a legitimate
future diagnostic, not performed here.

**Honest conclusion, consistent with this project's own now-repeated experience**: translating a
validated volatility forecast — however strong — into a confirmed position-sizing edge for an existing
directional strategy remains difficult on the sample sizes this project's own MNQ corpus provides (257
weekly trades). This is the fourth such attempt to find no significant benefit, now spanning both the
weak single-predictor and the strong joint-predictor version of the underlying forecast. Per RESEARCH_RULES.md
0.21, this specific engineering direction (VIX/volatility-conditioned sizing on Monday-RTH or H_S) is
reasonably deprioritized going forward absent a genuinely new construction idea — not because the
underlying volatility forecasts are doubted, but because four independently-reasonable attempts at this
specific translation have now converged on the same negative result.

## What does not change

Monday-RTH's own frozen construction and already-published performance figures are unaffected — this is
exploratory Stage 2 work, not a strategy change. Neither Hypothesis XXXX's, AAAAA's, BBBBB's, NNNNNN's,
nor OOOOOO's own frozen dispositions are affected. Not logged against the MNQ variant budget.
