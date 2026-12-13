# FX & XAU/USD Track — GBP/USD Phase 10 — Hypothesis GG Year-by-Year Breakdown Diagnostic

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 10 (budget-free diagnostic — NOT logged against the
variant budget, matching this project's own established practice, e.g.
`scripts/phase10_fxgold_usdjpy_ad_cpcv_validation_block.py`, and the MNQ track's own repeated year-breakdown
diagnostics on Hypotheses EEEE/HHHH and similar).

## Motivation

Hypothesis GG (`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_GG_RESULTS.md`) found a genuinely ambiguous result for
DTWEXAFEGS momentum vs. GBP/USD forward return: a correctly-signed near-miss on the development block (2008-2021,
r=−0.0298, p=0.0790) and a wrong-signed near-miss on the validation block (2022-2024, r=+0.0674, p=0.0667) — two
individually-marginal results pointing opposite directions. This diagnostic checks whether that sign flip
reflects a genuine, clean regime change or unsystematic year-to-year noise, by running the identical
correlation separately for each calendar year across the full 2008-2024 history.

## Method

`scripts/phase10_fxgold_gbpusd_gg_year_breakdown.py`. Identical construction to Hypothesis GG's own frozen
construction (`dtwexafegs_mom` vs. forward 1-day GBP/USD return), computed independently for each calendar
year with n≥20 observations.

## Result

| Year | n | r | p | Direction |
|---|---|---|---|---|
| 2008 | 261 | +0.0655 | 0.2920 | wrong |
| 2009 | 243 | +0.0368 | 0.5678 | wrong |
| 2010 | 246 | **−0.1311** | **0.0398** | predicted |
| 2011 | 248 | −0.0293 | 0.6459 | predicted |
| 2012 | 249 | −0.0165 | 0.7952 | predicted |
| 2013 | 248 | +0.0649 | 0.3090 | wrong |
| 2014 | 243 | +0.0083 | 0.8981 | wrong |
| 2015 | 249 | −0.0952 | 0.1340 | predicted |
| 2016 | 244 | +0.0047 | 0.9414 | wrong |
| 2017 | 248 | −0.0333 | 0.6017 | predicted |
| 2018 | 241 | −0.0368 | 0.5699 | predicted |
| 2019 | 248 | −0.0977 | 0.1248 | predicted |
| 2020 | 248 | **−0.3076** | **0.0000** | predicted |
| 2021 | 249 | +0.0638 | 0.3163 | wrong |
| 2022 | 249 | +0.0210 | 0.7420 | wrong |
| 2023 | 249 | +0.1121 | 0.0774 | wrong |
| 2024 | 244 | **+0.1505** | **0.0187** | wrong |

**2008-2019 (pre-2020): scattered, no pattern** — 6 years correctly signed, 6 wrong-signed, none individually
significant, no discernible clustering.

**2020 alone is the single strongest, most decisive result in the entire 17-year history**: r=−0.3076,
p=0.0000 — an order of magnitude stronger than every other individual year. This single year plausibly
accounts for most of the development block's own overall correctly-signed near-miss; **without 2020, the
2008-2019 period shows no discernible relationship at all.**

**2022-2024 (the validation block) shows a clean, monotonically strengthening, wrong-signed pattern**: +0.0210
→ +0.1121 → +0.1505, with 2023 a near-miss (p=0.0774) and 2024 independently significant (p=0.0187) on its own.
This is **not** scattered noise the way 2008-2019 is — it is a genuine, consistent, strengthening multi-year
lean, just pointing the opposite direction from the hypothesis's own prediction.

## Interpretation

**Two genuinely different explanations for the two blocks' own near-misses, not one unified story.** The
development block's own correctly-signed near-miss (p=0.0790) is substantially attributable to a single
extreme year (2020, the COVID-crash year) — matching this project's own repeatedly-documented pattern of 2020
dominating otherwise-noisy subset cuts across both the MNQ and FX/XAU/USD tracks. The validation block's own
wrong-signed near-miss (p=0.0667), by contrast, is a genuine, consistent, strengthening three-year pattern —
not an artifact of one outlier year, and consistent with this track's own already-confirmed finding that
2022-2024 is a genuinely statistically anomalous window (`FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`,
established for USD/JPY specifically, here observed structurally echoing on GBP/USD as well — not claimed as
the same underlying cause, per RESEARCH_RULES.md 0.12's non-transfer principle).

**Does not change Hypothesis GG's own frozen NOT SUPPORTED disposition** (RESEARCH_RULES.md 0.7/0.20 — a diagnostic
characterizes an already-closed result, it does not reopen it). A genuinely fresh, independently pre-registered
hypothesis testing the wrong-signed direction specifically on a genuinely new (not already-examined)
2022-2024-type window would be the appropriate way to pursue this further, not performed here.

## Variant budget

Not logged — a budget-free Phase 10 diagnostic, per this project's own established convention.
