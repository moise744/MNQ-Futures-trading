# MNQ — Phase 10 — Budget-Free Diagnostic: Hypothesis XXXX Year-by-Year Breakdown

**Date:** 2026-08-23
**Status:** Budget-free robustness diagnostic (RESEARCH_RULES.md 0.20) — not logged against the variant budget, not a
new hypothesis. Characterizes Hypothesis XXXX's own already-closed SUPPORTED disposition; does not reopen it
(RESEARCH_RULES.md 0.7).

---

## Motivation

Hypothesis XXXX (VIX level, day *t*, vs. MNQ's own forward RTH range, day *t+1*) was SUPPORTED with an
unusually strong and stable dev/validation result. Before treating this as fully settled, this project's own
established practice (already applied to several other strong or pooled results — see the FX & XAU/USD
track's own leave-one-out jackknife checks, and this MNQ session's own CPCV checks on Hypotheses HHHH/XXX) is
to check whether the pooled result reflects a genuinely stable, year-general relationship or is dominated by
one unusual year (most often 2020's COVID-crash volatility, a repeatedly-documented pattern in this project's
own history — the weekend-gap, DAX-spillover, and HYG/IEF credit-proxy candidates all previously showed this
signature).

## Method

Reused Hypothesis XXXX's own already-built panel (VIX close vs. next-day MNQ RTH range, identical construction,
no re-derivation), split by calendar year, Pearson correlation computed independently within each year.

## Result

| Year | n | r | p |
|---|---|---|---|
| 2020 | 253 | +0.5965 | 0.0000 |
| 2021 | 252 | +0.4791 | 0.0000 |
| 2022 | 256 | +0.2796 | 0.0000 |
| 2023 | 257 | +0.2674 | 0.0000 |
| 2024 (validation) | 258 | +0.4195 | 0.0000 |

**Every single year, independently, is correctly signed and significant at p=0.0000 — 5 of 5 years, spanning
both the entire development block and the validation block on their own terms.** This is the most broadly,
year-independently robust result this entire MNQ Scalping Edge Discovery session has produced — genuinely
distinct from the repeatedly-documented "2020 alone dominates an otherwise-flat pooled result" pattern this
project has found elsewhere. 2020 does show the strongest individual-year correlation (r=+0.597, consistent
with that year's own extreme, well-documented volatility), and there is a visible, monotonic-ish decline
through 2022-2023 before strengthening again in 2024 — but even the weakest single year (2023, r=+0.267) is
independently, decisively significant on its own 257-observation sample.

## Interpretation

**This materially strengthens confidence that Hypothesis XXXX's own pooled SUPPORTED result reflects a
genuine, broadly-distributed, regime-general relationship, not an artifact of any single unusual year or
volatility regime.** Does not change Hypothesis XXXX's own frozen SUPPORTED disposition (RESEARCH_RULES.md 0.7/0.20 —
this diagnostic characterizes, it does not reopen, an already-closed result). Not logged against the variant
budget.
