# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis Z Results: AAII Weekly Retail Sentiment (Contrarian Risk-Unwind Channel)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_Z_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 actually PASSES (a genuine, barely-significant correctly-signed development-block result), but Gate 2 fails to corroborate — a materially different failure shape from USD/JPY-Z's own decisive wrong-signed rejection

## Gate 1 — Development block (2008-2021)

n=729 AAII weekly reports. Pearson r=−0.0733, **p=0.0478** — correctly signed (predicted negative) and
significant, clearing α=0.05 by a narrow margin.

**Gate 1 PASSES** — a genuine, if marginal, development-block result in the predicted direction.

## Gate 2 — Validation block (2022-2024)

n=155 AAII weekly reports. Pearson r=−0.0266, p=0.7421 — correctly signed but far from significant, does not
corroborate the development block's own (marginal) finding.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A genuinely different failure shape from USD/JPY-Z's own result.** USD/JPY-Z found a *decisively wrong-
signed, significant* development-block result (p=0.0294, opposite direction from predicted) — a clean
rejection of the classic contrarian-risk-unwind mechanism on that pair. EUR/USD-Z, by contrast, finds a
correctly-signed, marginally-significant development-block result (Gate 1 actually passes) that simply lacks
corroboration in the smaller validation sample — underpowered rather than contradicted.

**This is consistent with, though does not independently confirm, this session's own broader finding** (via
Hypothesis Y's OLS decomposition) that EUR/USD does not share USD/JPY's own anomalous, cross-block-unstable
relationship with risk-sentiment measures — EUR/USD's own AAII result, while not clearing this track's own
two-gate bar, at least points consistently in the classic contrarian direction across both blocks, unlike
USD/JPY's own outright directional rejection.

**GBP/USD replication** is named as the natural next step to complete the 3-pair picture for this data type,
not performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=26`. **EUR/USD variant budget: 26 of 40 used, 14
remaining.**
