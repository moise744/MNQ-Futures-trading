# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis Z Results: AAII Weekly Retail Sentiment (Contrarian Risk-Unwind Channel)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_Z_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — wrong-signed and weak in both blocks, completing a genuine three-way divergence across the AAII-sentiment family

## Gate 1 — Development block (2008-2021)

n=729 AAII weekly reports. Pearson r=+0.0199, p=0.5921 — **wrong-signed** (predicted negative) and far from
significance.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=155 AAII weekly reports. Pearson r=+0.0500, p=0.5364 — **wrong-signed** and also far from significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED.**

## Interpretation

**Completes the AAII-sentiment family with a genuine three-way divergence, no two pairs sharing the same
shape** — matching this track's own recurring pattern for calendar/sentiment candidates (already documented
for turn-of-month, Monday day-of-week, election-year seasonality, and monthly-pivot magnet):

- **USD/JPY-Z**: development-block WRONG-signed and SIGNIFICANT (r=+0.0807, p=0.0294) — a decisive rejection
  that additionally replicated Hypothesis C's own wrong-signed VIX pattern.
- **EUR/USD-Z**: development-block correctly signed and marginally SIGNIFICANT (r=−0.0733, p=0.0478, Gate 1
  actually passes), not corroborated by validation.
- **GBP/USD-Z** (this hypothesis): wrong-signed and weak throughout, neither block coming close to
  significance.

**No consistent cross-pair pattern emerges for this data type.** Unlike the OLS-decomposition family (this
same session's own Hypotheses BB/Y/Y), where EUR/USD and GBP/USD broadly agreed with each other against
USD/JPY's own instability, the raw AAII-sentiment correlation shows no such alignment — each pair's own result
is distinct. This closes the AAII-sentiment family across all three pairs — none supported, with the most
informative single result remaining USD/JPY-Z's own decisive, significant wrong-signed finding (which
independently corroborated Hypothesis C's own pattern on that pair specifically).

## Variant budget

Logged via `engine/fxgold_gbpusd_variant_budget.py`, `trial_id=26`. **GBP/USD variant budget: 26 of 40 used, 14
remaining.**
