# FX & XAU/USD Track — EUR/USD + GBP/USD Phase 10 — Hypotheses II/HH Year-by-Year Breakdown Diagnostic

**Track:** FX & XAU/USD, pairs: **EUR/USD and GBP/USD**. **Phase:** 10 (budget-free diagnostic — NOT logged
against the variant budget, matching this project's own established practice).

## Motivation

EUR/USD Hypothesis II and GBP/USD Hypothesis HH (`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_II_RESULTS.md`,
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_HH_RESULTS.md`) both found a strong, nearly-identical validation-block
(2022-2024) CPI-magnitude effect (p=0.0004, p=0.0008), pooled into Cross-Pair Hypothesis LL (Gate 2 p=0.0000).
Following this project's own established practice of characterizing a pooled multi-year result at the
individual-year level (the dollar-momentum family's own year-breakdown diagnostics, which found a single
dominant year — 2020 — driving most of the effect), this diagnostic checks whether the CPI-magnitude
validation-block effect is similarly concentrated in one year, or is genuinely distributed across the
3-year validation window.

## Method

`scripts/phase10_fxgold_eurusd_gbpusd_ii_hh_year_breakdown.py`. Identical `|2-day price reaction|` construction
already used in Hypotheses GG/II/HH, computed independently for each of the three validation years (2022,
2023, 2024), for both pairs.

## Result

| Year | EUR/USD diff | EUR/USD p | GBP/USD diff | GBP/USD p |
|---|---|---|---|---|
| 2022 | +0.002808 | **0.0324** | +0.002541 | 0.4464 |
| 2023 | +0.005612 | **0.0000** | +0.004564 | **0.0000** |
| 2024 | +0.000723 | 0.3512 | +0.002362 | **0.0104** |

## Interpretation — a genuinely distributed effect, NOT a single-dominant-year artifact

**Unlike the dollar-momentum family's own year-breakdown finding (where a single year, 2020, overwhelmingly
dominated the entire pooled result), the CPI-magnitude effect is present in TWO of the three validation years
for each pair — but the two years are not identical between pairs.** EUR/USD shows significant effects in 2022
(p=0.0324) and 2023 (p=0.0000), with 2024 weak (p=0.3512). GBP/USD shows significant effects in 2023 (p=0.0000)
and 2024 (p=0.0104), with 2022 weak (p=0.4464). **2023 is the one year both pairs agree on decisively** — both
show their own single strongest, most significant result that year (p=0.0000 for both), with closely comparable
effect sizes (EUR/USD +0.0056, GBP/USD +0.0046).

This is a materially more reassuring pattern than a single-year artifact would be: the pooled validation-block
result is not merely "one extreme year inflating an otherwise-flat 3-year average" — it reflects a genuinely
recurring, if not perfectly year-for-year identical, effect across most of the validation window for both
pairs. 2023 in particular — the ECB's own continued aggressive tightening year and a year of persistent,
closely-watched core-inflation stickiness across both the Eurozone and UK — stands out as the single most
informative individual year in this entire family, consistent with (though not proof of) the already-disclosed
speculative explanation that historically salient, closely-watched central-bank tightening cycles may be
what makes a single CPI print's own market-moving content unusually large during specific windows.

## What this does not change

Does not reopen or change EUR/USD-II's, GBP/USD-HH's, or Cross-Pair Hypothesis LL's own frozen dispositions
(RESEARCH_RULES.md 0.7/0.20) — a diagnostic characterizes an already-closed result, it does not reopen it. Materially
strengthens (does not merely restate) confidence that the pooled validation-block finding reflects a genuine,
if unevenly-distributed, cross-pair pattern rather than a single-year statistical artifact.

## Variant budget

Not logged — a budget-free Phase 10 diagnostic.
