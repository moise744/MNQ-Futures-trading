# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis CC Results: Weekly Initial Jobless Claims (ICSA) — "Bad News Is Good News" Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_CC_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — an essentially exact-zero clean null on the development block, materially cleaner than USD/JPY-EE's own weak-but-nonzero result

## Gate 1 — Development block (2008-2021)

n=730 ICSA weekly reports. Pearson correlation: `icsa_change` vs. forward 1-week EUR/USD return.

r=+0.0021, p=0.9551 — correctly signed (predicted positive) but the two variables are essentially unrelated.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=155 ICSA weekly reports.

r=+0.0169, p=0.8343 — correctly signed but likewise essentially flat.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A cleaner, more decisive null than USD/JPY-EE's own comparable result.** USD/JPY-EE found a weak but
nonzero correctly-signed correlation in both blocks (dev r=−0.0257, validation r=−0.0617) — small, not
significant, but at least directionally present. EUR/USD-CC's own development-block correlation (r=+0.0021)
is over ten times smaller in magnitude, essentially indistinguishable from exact zero. No evidence whatsoever
that weekly initial jobless claims carry forward-looking information for EUR/USD at this 1-week horizon.

Not chased into a further hypothesis this round (RESEARCH_RULES.md 0.7). A GBP/USD replication (Hypothesis DD) is the
natural next step to complete the 3-pair picture for this family.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=29`. **EUR/USD variant budget: 29 of 40 used,
11 remaining.**
