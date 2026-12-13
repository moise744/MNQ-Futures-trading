# FX & XAU/USD Track — USD/JPY Phase 10 — Hypothesis F Year-by-Year Breakdown Diagnostic

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 10 (budget-free diagnostic — NOT logged against the
variant budget). Completes the 3-pair picture alongside
`reports/FXGOLD_EURUSD_GBPUSD_PHASE10_HYPOTHESIS_BB_CC_YEAR_BREAKDOWN.md`.

## Motivation

Hypothesis F (`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_F_RESULTS.md`) found a genuine near-miss for DTWEXBGS
momentum vs. USD/JPY's own forward return in development (r=+0.0453, p=0.0628, correctly signed) with a weak,
non-significant validation result (r=−0.0066, p=0.8608) — USD/JPY was the one pair of the three that did **not**
show the striking validation-block reversal EUR/USD (BB) and GBP/USD (CC) both showed. Having found that
EUR/USD's and GBP/USD's own dev-block near-misses were substantially 2020-dominated and their validation
reversals were concentrated in 2023 specifically, this diagnostic completes the picture by running the same
year-by-year breakdown on USD/JPY.

## Method

`scripts/phase10_fxgold_usdjpy_f_year_breakdown.py`. Identical `dxy_mom` construction, per calendar year,
2008-2024.

## Result

| Year | n | r | p |
|---|---|---|---|
| 2008 | 256 | +0.1325 | 0.0341 * |
| 2009 | 243 | +0.0788 | 0.2207 |
| 2010 | 245 | −0.1051 | 0.1006 |
| 2011 | 249 | −0.0557 | 0.3816 |
| 2012 | 248 | −0.1183 | 0.0628 * |
| 2013 | 248 | +0.0102 | 0.8732 |
| 2014 | 246 | −0.0003 | 0.9963 |
| 2015 | 249 | −0.0294 | 0.6438 |
| 2016 | 248 | +0.0531 | 0.4052 |
| 2017 | 249 | +0.0023 | 0.9714 |
| 2018 | 248 | −0.0196 | 0.7587 |
| 2019 | 248 | −0.0595 | 0.3510 |
| **2020** | 250 | **+0.3168** | **0.0000** |
| 2021 | 249 | −0.0491 | 0.4405 |
| 2022 | 250 | +0.0380 | 0.5499 |
| 2023 | 249 | −0.0341 | 0.5928 |
| 2024 | 250 | +0.0013 | 0.9831 |

## Interpretation — a genuinely important cross-pair convergence, only visible once all three pairs' own 2020 results are compared in a common direction

**USD/JPY's own 2020 result (r=+0.3168, p=0.0000) is, on its face, the opposite sign from EUR/USD's
(r=−0.3098) and GBP/USD's (r=−0.2965) — but USD/JPY uses the opposite quoting convention** (JPY-per-USD, vs.
EUR/USD's and GBP/USD's own USD-per-foreign-currency convention). **Once translated to a common economic
direction, all three pairs show the identical underlying relationship in 2020: the dollar's own recent
positive momentum predicted further dollar strengthening, across all three major USD pairs simultaneously, each
at p=0.0000, each with a similar effect magnitude (r≈0.30-0.32).** This is a materially stronger and more
coherent finding than "2020 happens to dominate three separate noisy subset cuts" — it is a **genuine,
powerful, cross-pair-consistent dollar-momentum effect specific to 2020** (plausibly connected to the initial
COVID-19 dollar-liquidity crunch and the Fed's own extraordinary subsequent response, though this diagnostic
does not test that specific causal story).

**USD/JPY does NOT share the 2023-specific reversal found on EUR/USD and GBP/USD.** USD/JPY's own 2023 result
(r=−0.0341, p=0.5928) is wrong-signed but nowhere near significant — a world away from EUR/USD's (r=+0.1482,
p=0.0193) and GBP/USD's (r=+0.1475, p=0.0199) own significant, near-identical reversals that same year. This
sharply localizes, rather than merely restates, the already-known finding that USD/JPY was "the quiet outlier"
not sharing the EUR/USD+GBP/USD validation-block reversal (`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_BB_RESULTS.md`)
— specifically, it is 2023 (not 2022 or 2024) where USD/JPY's own behavior diverges most clearly from the other
two pairs.

## Combined three-pair picture (this diagnostic + the EUR/USD+GBP/USD one)

| Year | USD/JPY r (own convention) | EUR/USD r | GBP/USD r | Same economic direction? |
|---|---|---|---|---|
| 2020 | +0.3168 (p=0.0000) | −0.3098 (p=0.0000) | −0.2965 (p=0.0000) | **Yes — all three: dollar strengthens on its own recent momentum** |
| 2023 | −0.0341 (p=0.5928, ns) | +0.1482 (p=0.0193) | +0.1475 (p=0.0199) | **No — USD/JPY shows nothing, EUR/USD & GBP/USD both show a significant reversal** |

**Does not change Hypothesis F's own frozen NOT SUPPORTED disposition** (RESEARCH_RULES.md 0.7/0.20). The 2020 finding
is disclosed as a genuinely notable descriptive fact about that specific year across this track's entire
dollar-momentum family, not elevated to a new claim or reopening — a future, freshly pre-registered hypothesis
specifically targeting 2020-type extreme-dollar-liquidity-event windows (if a rule for identifying such windows
in advance could be defined) is named as a legitimate, speculative future candidate, not pursued here.

## Variant budget

Not logged — a budget-free Phase 10 diagnostic.
