# MNQ — Phase 10 — Budget-Free Diagnostic: Hypothesis BBBBB Year-by-Year Breakdown

**Date:** 2026-08-23
**Status:** Budget-free robustness diagnostic (RESEARCH_RULES.md 0.20) — not logged against the variant budget, not a
new hypothesis. Characterizes Hypothesis BBBBB's own already-closed SUPPORTED disposition; does not reopen it
(RESEARCH_RULES.md 0.7).

---

## Motivation

Hypothesis BBBBB's own dev/validation results showed a striking contrast: in the pooled 2020-2023 development
block, both VIX and MNQ's own trailing RTH range were independently significant predictors of forward range;
in the 2024 validation block, only VIX remained significant, with trailing range's own coefficient collapsing
to essentially exactly zero (p=0.9041). Before treating this as a clean "dev vs. validation" break, this
diagnostic checks whether the transition is genuinely a validation-block-specific event or a smoother,
already-visible trend within the development block itself.

## Method

Reused BBBBB's own already-built panel and z-score means/stds (frozen from the dev block, unchanged), refit
the identical joint OLS regression independently within each calendar year, 2020-2024.

## Result

| Year | n | VIX coef | VIX p | Trailing-range coef | Trailing-range p | R² |
|---|---|---|---|---|---|---|
| 2020 | 253 | +27.68 | 0.0000 | +48.38 | **0.0000** | 0.450 |
| 2021 | 252 | +62.94 | 0.0001 | +40.16 | **0.0000** | 0.299 |
| 2022 | 256 | +58.61 | 0.0006 | +20.18 | **0.0076** | 0.104 |
| 2023 | 257 | +52.03 | 0.0001 | +9.64 | **0.1924** | 0.078 |
| 2024 (validation) | 258 | +137.21 | 0.0000 | −0.98 | **0.9041** | 0.176 |

**A genuinely clean, monotonic pattern, not a single dev/validation break**: VIX's own coefficient stays
significant at p<0.001 in every single year, with no consistent weakening trend (2024 in fact shows its own
largest coefficient of the five years). **MNQ's own trailing-range coefficient, by contrast, decays smoothly
and monotonically across all five years** — highly significant in 2020-2021, weaker but still significant in
2022, no longer significant by **2023** (p=0.1924, still within the development block itself, not the
validation block), and essentially exactly zero by 2024. The year-level R² also declines steadily from 2020's
own exceptionally high 0.450 down to the 0.08-0.18 range from 2022 onward — consistent with 2020's own
well-documented, unusually extreme COVID-era volatility regime inflating that single year's own explanatory
power for both predictors simultaneously.

## Interpretation

**This materially sharpens, rather than merely confirms, BBBBB's own already-disclosed reading.** The dev/
validation contrast reported in BBBBB's own results was not an artifact of the 2020-2023/2024 split boundary
specifically — the erosion of MNQ's own trailing-range's own marginal predictive power (once VIX is known) was
already underway within the development block itself, becoming non-significant a full year before the
validation block began. **VIX's own forward-volatility relationship, by contrast, shows no comparable decay in
any year** — the single most temporally stable predictor this project's own MNQ Scalping Edge Discovery
sub-direction has found this session. Does not change Hypothesis BBBBB's own frozen SUPPORTED disposition
(RESEARCH_RULES.md 0.7/0.20 — this diagnostic characterizes, it does not reopen, an already-closed result). Not
logged against the variant budget.
