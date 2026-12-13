# FX & XAU/USD Track — USD/JPY Phase 10: Characterizing the 2022-2024 Validation Block Against the Historical Distribution of Comparable Windows

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Budget-free diagnostic — NOT logged against the variant budget**,
matching this track's own established precedent (the A/D CPCV diagnostic,
`reports/FXGOLD_USDJPY_PHASE10_HYPOTHESIS_AD_CPCV_VALIDATION_BLOCK.md`) and the MNQ track's own precedent for
this exact kind of question (`DISCOVERY_2022_REGIME_CHARACTERIZATION.md`).

## Motivation

Three genuinely unrelated USD/JPY Phase 5 hypotheses — A (10-year Treasury yield), D (WTI oil), and E (April
calendar seasonality) — all show the identical pattern: development block (2008-2021) fails or is wrong-signed,
while the 2022-2024 validation block shows a significant or near-significant, correctly-signed effect. Since a
calendar classification (E) shares no economic content whatsoever with a bond yield (A) or an oil price (D),
this pattern is unlikely to be explained by any of the three predictors' own specific stories. **This diagnostic
asks directly**: is 2022-2024 simply an unusually extreme 3-year window in USD/JPY's own history — high
volatility, a strong sustained trend, or both — such that almost any test run against it would show inflated
apparent significance regardless of the predictor's true content?

## Method

Built the full daily-return series for USD/JPY, 2008-01-06 to 2024-12-31 (5,300 trading days). Computed 217
overlapping 756-trading-day (~3-year) windows, stepped every 21 trading days (~1 month) across the full period.
For each window: annualized return, annualized realized volatility, skew, kurtosis, lag-1 autocorrelation,
maximum drawup, and maximum drawdown. Compared the actual 2022-2024 window's own statistics against the
empirical percentile of this historical distribution (the target window is itself one member of the historical
distribution, included deliberately — this is a real sub-period being compared to its own broader history, not
an out-of-sample question).

## Results

| Metric | 2022-2024 (target) | Historical mean (217 windows) | Historical std | Target percentile |
|---|---|---|---|---|
| Annualized return | +31.17% | +6.67% | 17.98% | **93.1%** |
| Annualized volatility | 9.67% | 8.48% | 1.60% | **88.5%** |
| Skew | −0.64 | +0.05 | 0.52 | 13.8% |
| Kurtosis | 3.55 | 4.83 | 2.18 | 30.0% |
| Lag-1 autocorrelation | −0.0016 | −0.0054 | 0.029 | 55.3% |
| Max drawup | +33.94% | +15.43% | 13.08% | **90.8%** |
| Max drawdown | −1.25% | −8.57% | 7.93% | 81.1% |

## Interpretation

**2022-2024 IS a genuine statistical outlier** relative to USD/JPY's own broader 2008-2024 history on both
trend magnitude (93.1st percentile — one of the strongest, most sustained directional 3-year runs in the entire
17-year sample) and realized volatility (88.5th percentile). It also shows an unusually shallow maximum drawdown
(81.1st percentile, meaning the trend was unusually persistent with few meaningful pullbacks) and an unusually
skewed, non-symmetric return distribution (13.8th skew percentile — a large negative skew, consistent with a
market that rallied steadily punctuated by occasional sharp reversals).

**This provides genuine, quantitative support for the "macro-anomalous window" explanation** already flagged
qualitatively in Hypotheses D and E's own results reports: 2022-2024 was not an ordinary 3-year period for
USD/JPY — it was one of the most extreme trending, moderately-high-volatility windows in this instrument's own
recent history. A window this unusual is precisely the kind of period where many statistically unrelated
predictors can appear to "work" purely because almost any variable that happened to be correlated with the
dominant trend during that specific window (rising yields, rising oil, or even an arbitrary calendar
classification landing disproportionately on trending days) will show an inflated apparent effect, without this
implying any of those predictors carries genuine, regime-general forward-looking information.

**This does not retroactively change any of Hypotheses A, D, or E's own frozen NOT SUPPORTED dispositions**
(RESEARCH_RULES.md 0.7 — a diagnostic characterizes the broader pattern, it does not reopen an already-closed result)
and does not itself constitute or license a new hypothesis test. It does, however, materially sharpen how any
future hypothesis's own validation-block result should be read: **a "significant" 2022-2024 validation-block
finding should now be treated with elevated skepticism by default**, specifically because this window is now
independently confirmed to be a genuine statistical outlier on trend and volatility — not treated as ordinary
regime coverage the way a typical 3-year sub-period would be. Any future hypothesis whose *entire* evidentiary
case rests on a 2022-2024-concentrated effect, with a clean development-block null or wrong sign, should be
regarded as substantially weaker evidence than an equivalently-sized effect found on a more representative
window, until independently corroborated by a different, non-overlapping period (e.g. the reserved 2025-present
holdout, which remains untouched and available for this purpose once/if a strategy actually reaches that stage).

**A natural, well-motivated future step** (not performed here) would be to re-run this same 217-window
characterization for EUR/USD's own price series, checking whether the same 2022-2024 outlier status holds
there too — EUR/USD-B and EUR/USD-C's own comparatively weaker, less consistent validation-block results
(near-misses rather than clean significance) are informally consistent with EUR/USD's 2022-2024 window being
less extreme than USD/JPY's own, but this has not been formally checked.
