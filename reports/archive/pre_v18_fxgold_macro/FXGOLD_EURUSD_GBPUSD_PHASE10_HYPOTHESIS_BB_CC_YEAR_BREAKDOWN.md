# FX & XAU/USD Track — EUR/USD + GBP/USD Phase 10 — Hypotheses BB/CC Year-by-Year Breakdown Diagnostic

**Track:** FX & XAU/USD, pairs: **EUR/USD and GBP/USD**. **Phase:** 10 (budget-free diagnostic — NOT logged
against the variant budget, matching this project's own established practice, most recently
`reports/FXGOLD_GBPUSD_PHASE10_HYPOTHESIS_GG_YEAR_BREAKDOWN.md`).

## Motivation

EUR/USD Hypothesis BB and GBP/USD Hypothesis CC (`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_BB_RESULTS.md`,
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_CC_RESULTS.md`) both found a striking pooled validation-block (2022-
2024) reversal of the DTWEXBGS (broad dollar index) momentum relationship, with near-identical coefficients
(+0.138224 vs. +0.140720) and both independently significant. Following directly from the GBP/USD-GG
diagnostic's own finding that a superficially similar DTWEXAFEGS pooled result was actually a 2020-dominated
development block plus a genuinely-distributed-but-strengthening 2022-2024 validation trend, this diagnostic
checks whether the BB/CC pooled reversal is similarly a clean multi-year pattern or is itself concentrated in
a narrower window.

## Method

`scripts/phase10_fxgold_eurusd_gbpusd_bb_cc_year_breakdown.py`. Identical construction to Hypotheses BB/CC's
own frozen `dxy_mom` predictor (DTWEXBGS's own already-realized prior-day return), computed independently for
each calendar year across the full 2008-2024 history, for both pairs.

## Result

| Year | EUR/USD r | EUR/USD p | GBP/USD r | GBP/USD p |
|---|---|---|---|---|
| 2008 | +0.0163 | 0.7937 | +0.0477 | 0.4426 |
| 2009 | +0.0726 | 0.2540 | +0.0089 | 0.8907 |
| 2010 | −0.0373 | 0.5603 | **−0.1257** | **0.0489** |
| 2011 | +0.0312 | 0.6225 | −0.0257 | 0.6871 |
| 2012 | −0.0065 | 0.9188 | +0.0033 | 0.9582 |
| 2013 | +0.0496 | 0.4384 | +0.0324 | 0.6115 |
| 2014 | +0.0232 | 0.7189 | +0.0074 | 0.9087 |
| 2015 | −0.0588 | 0.3554 | −0.1084 | 0.0878 |
| 2016 | +0.0443 | 0.4881 | +0.0535 | 0.4056 |
| 2017 | +0.0661 | 0.2989 | −0.0037 | 0.9544 |
| 2018 | −0.0240 | 0.7073 | −0.0215 | 0.7396 |
| 2019 | −0.0429 | 0.5011 | −0.0954 | 0.1340 |
| **2020** | **−0.3098** | **0.0000** | **−0.2965** | **0.0000** |
| 2021 | −0.0392 | 0.5386 | +0.0400 | 0.5297 |
| 2022 | +0.0381 | 0.5492 | −0.0075 | 0.9059 |
| **2023** | **+0.1482** | **0.0193** | **+0.1475** | **0.0199** |
| 2024 | +0.0943 | 0.1372 | **+0.1641** | **0.0102** |

## Interpretation

**2020 dominates both pairs' own development-block picture, exactly matching the GBP/USD-GG diagnostic's own
finding for DTWEXAFEGS** — EUR/USD (r=−0.3098, p=0.0000) and GBP/USD (r=−0.2965, p=0.0000) show nearly
identical, decisively significant 2020-only correlations, an order of magnitude stronger than any other
individual year for either pair. **This confirms, with a second predictor (the broad DTWEXBGS index, not just
the G10-targeted DTWEXAFEGS sub-index), that 2020 is the single dominant driver of these pairs' own dev-block
dollar-momentum relationship** — the COVID-crash year, once again matching this project's own repeatedly-
documented pattern of 2020 dominating otherwise-noisy subset cuts.

**The pooled validation-block reversal is genuinely NOT an evenly-distributed 3-year pattern — it is
concentrated specifically in 2023, with 2024 contributing more weakly and 2022 contributing almost nothing.**
2023 shows nearly identical, independently significant correlations for both pairs (EUR/USD r=+0.1482,
p=0.0193; GBP/USD r=+0.1475, p=0.0199) — a striking cross-pair coincidence in both magnitude and significance.
2024 shows a weaker, non-significant lean for EUR/USD (r=+0.0943, p=0.1372) but an independently significant
one for GBP/USD (r=+0.1641, p=0.0102). **2022 itself shows almost no relationship for either pair, and the two
pairs even disagree on sign that year** (EUR/USD +0.0381, ns; GBP/USD −0.0075, ns) — the pooled 2022-2024
validation-block statistic's own apparent "3-year strengthening trend" (as characterized in the original BB/CC
results and in this track's own consolidated synthesis document) is a genuine description of the pooled
number, but the year-level view shows it is really a 2023-(and to a lesser extent 2024)-specific phenomenon,
not a smooth multi-year build.

## A disclosed refinement to prior framing, not a reopening

This does not change Hypotheses BB's or CC's own frozen NOT SUPPORTED dispositions (RESEARCH_RULES.md 0.7/0.20 — a
diagnostic characterizes an already-closed result, it does not reopen it). It does, however, **refine** how
the pooled validation-block reversal should be described going forward: "a validation-block-specific,
statistically significant reversal" remains an accurate description of the pooled 2022-2024 statistic, but
"a clean 3-year strengthening pattern" (language used in this track's own consolidated synthesis document,
`reports/FXGOLD_EDGE_HUNTING_SESSION_CONSOLIDATED_SYNTHESIS.md`, describing the DTWEXAFEGS family) should not
be assumed to apply identically to the DTWEXBGS family without checking — here, the reversal is more
concentrated in a single year (2023) than a smooth trend. The synthesis document's own table entry for this
family is updated alongside this diagnostic to reflect the distinction.

## Variant budget

Not logged — a budget-free Phase 10 diagnostic, per this project's own established convention.
