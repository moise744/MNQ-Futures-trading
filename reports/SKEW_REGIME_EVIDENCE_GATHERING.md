# Evidence-Gathering: CBOE SKEW Tail-Risk-Hedging-Demand Candidate — Disconfirmed, Same Pattern as VIX

**Not a pre-registered hypothesis test.** Follows this project's own established two-stage precedent. **Result:
the claim's own predicted direction does not hold in the pooled data, and what does appear is unstable across
years — the same disposition class as the earlier VIX-level regime check.** No variant-budget trial consumed.

## 1. The candidate

`GENUINELY_NEW_MECHANISM_FAMILIES_2026-08-07.md` Candidate 2: the CBOE SKEW index measures the relative price
of far out-of-the-money S&P 500 puts vs. calls — tail-hedging demand, distinct from VIX's overall
expected-volatility level (already tested this session, wrong sign, disconfirmed). Real peer-reviewed research
(ScienceDirect: "Skew index: Descriptive analysis, predictive power, and short-term forecast") finds
negative-SKEW-derived measures have genuine predictive power for downturns — the claim's predicted direction:
**elevated SKEW should precede below-average forward MNQ returns** (a downside-risk warning).

**Data acquired and verified**: daily SKEW closes, 2020-2025, from Yahoo Finance's public chart API (the same
technique already validated for VIX this session). Boundary-checked against a web-reported value (161.86 on
2025-12-15) — **exact match**. Note: the data's own maximum (183.12 on 2025-02-18) is higher than the
web-reported "all-time high" figure, suggesting that reported figure was likely a 52-week-high framing at the
time it was published rather than a literal all-time high — noted for completeness; does not affect confidence
in the boundary-check match itself, which was exact.

## 2. Checks performed (`scripts/skew_regime_evidence_gathering.py`, same method as the VIX check)

Causal trailing-252-day SKEW percentile computed for each MNQ trading day (2020-2023 development block, never
using future SKEW information), forward MNQ returns at 5/20/60-day horizons compared across SKEW-percentile
regimes.

### Check 1 — do the extremes behave as the claim predicts?

| Horizon | Overall mean (pts) | High-SKEW (≥90th pctile) mean | p (vs overall) | Low-SKEW (≤10th pctile) mean | p (vs overall) |
|---|---|---|---|---|---|
| 5d | +22.72 | **+109.77** | **0.000** | −25.16 | 0.328 |
| 20d | +74.70 | **+410.31** | **0.000** | +62.16 | 0.869 |
| 60d | +154.92 | **+671.44** | **0.000** | **−139.76** | **0.007** |

**High-SKEW days show strongly positive, highly significant forward returns at every horizon — the opposite of
the claimed downside-risk warning.**

### Check 2 — full-range correlation, not just the extremes

| Horizon | n | Pearson r (SKEW pctile, fwd return) | p |
|---|---|---|---|
| 5d | 720 | +0.104 | 0.005 |
| 20d | 705 | +0.185 | <0.001 |
| 60d | 665 | +0.322 | <0.001 |

**Positive and significant at every horizon — the opposite direction from the claim.**

### Check 3 — regime breakdown

20-day correlation by year: 2021 r=+0.002 (p=0.975, flat), 2022 r=**−0.437** (p<0.0001, *matching* the claim's
predicted direction), 2023 r=−0.163 (p=0.017, also claim-consistent). **The pooled full-sample result (positive)
is not reproduced within any individual year that shows a significant effect — 2022 and 2023 both go the
*opposite* direction from the pooled result.** This is very likely a between-year aggregation effect (a
Simpson's-paradox-shaped pattern): both SKEW's typical level and MNQ's realized forward returns shifted
substantially across 2020-2023's very different regimes (COVID crash/recovery, 2021 bull, 2022 bear, 2023
recovery), so pooling across years can produce a correlation driven by which *year* a day falls in, not by
SKEW's own within-year informational content — the same aggregation risk already flagged conceptually for
this project's regime-diverse corpus, now observed concretely.

## 3. Interpretation

This is not a clean miss — it is a **wrong-signed pooled result whose only internally-consistent-with-the-claim
evidence appears when years are examined individually**, and even then only in 2 of 3 years with enough data
to check. The most plausible honest explanation, paralleling the VIX check's own conclusion: this project's
2020-2023 window mixes structurally different volatility/tail-risk episodes (a V-shaped 2020 shock, a grinding
2022 bear market, and calmer surrounding periods) that a simple, unconditional SKEW-percentile framing cannot
distinguish, producing an unstable, largely spurious pooled correlation.

**This candidate is not carried forward to pre-registration**, and — per RESEARCH_RULES.md §0.7's discipline against
re-specifying after seeing an unfavorable result (already applied identically to the VIX check) — the apparent
2022/2023 claim-consistent pattern is **not** adopted as a new, narrower candidate on the strength of this same
look at the data. If a year-conditioned or regime-conditioned SKEW candidate is ever pursued, it must be
independently motivated and pre-registered on its own terms.

## 4. Disposition

**Closed at the Discovery stage, honestly, without forcing a trial.** No variant-budget cost. Data
infrastructure (`data/skew/`, `scripts/build_skew_dataset.py`) preserved as a reusable project asset. This is
the second volatility-surface-based candidate this session (after VIX level) to show this exact
wrong-signed/unstable disposition — worth noting as a pattern, per RESEARCH_RULES.md §0.21, before further unprompted
volatility-surface-based candidates are pursued without a materially different angle.
