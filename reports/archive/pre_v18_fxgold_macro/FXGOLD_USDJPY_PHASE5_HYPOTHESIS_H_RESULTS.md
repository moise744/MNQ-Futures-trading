# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis H Results: CFTC Positioning Extremity, Tail-Only Construction (|z| > 2)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_H_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — small restricted samples, neither gate significant, dev wrong-signed

## Gate 1 — Development block (2011-2021), restricted to |z| > 2

Of 547 total matched weekly observations, only **48** meet the |z|>2 threshold — a genuinely small restricted
sample, disclosed in advance as a real possibility (§4/§7 of the pre-registration). r=−0.0888, p=0.4620 —
wrong-signed (predicted positive) and, with such a wide confidence interval (CI=[−0.3290,+0.2004]), essentially
uninformative about the true sign either way.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), restricted to |z| > 2, reported for transparency

Of 157 total matched weekly observations, only **21** meet the threshold. r=+0.0490, p=0.8432 — correctly
signed but the sample is too small and the confidence interval too wide (CI=[−0.3529,+0.4385]) to draw any
meaningful conclusion.

**Gate 2 FAILS.**

## Interpretation

**This result does not meaningfully strengthen or further weaken Hypothesis G's own already-decisive full-
sample null** — with only 48 and 21 observations respectively, neither gate here has the statistical power to
distinguish a real tail-only effect from noise; the wide confidence intervals in both blocks comfortably
contain both zero and modest effects in either direction. This is honestly reported as an **underpowered,
inconclusive-leaning-negative result**, not a decisive rejection of the tail-extremity hypothesis the way
Hypothesis G's own full-sample test was a decisive rejection of the always-on linear relationship.

**A genuine limitation of testing tail-extremity claims on weekly-resolution COT data over an 11-year sample**:
a 52-week rolling z-score threshold of 2 standard deviations is, by construction, a rare event (roughly the
expected ~2-3% of weeks under a normal-ish distribution), and 11 years of weekly data simply does not contain
enough such rare events to power a confident test. This is disclosed as a structural limitation of this
specific design (weekly COT resolution × 11-year sample × tail threshold), not a flaw unique to this
hypothesis's own reasoning — any future tail-extremity COT test on this project's own currently-owned data
would face the same basic power constraint, worth keeping in mind before investing further variant-budget in
this specific direction without either a lower threshold (trading specificity for power) or a longer available
sample.

**Combined disposition with Hypothesis G**: both the always-on linear relationship (G) and the tail-only
variant (H) are now NOT SUPPORTED for USD/JPY — G decisively, H inconclusively due to sample size. Per
RESEARCH_RULES.md 0.21's deprioritization (not impossibility) principle, this specific predictor/target construction is
reasonably deprioritized for USD/JPY going forward absent new evidence (a longer available COT history, or a
different threshold/lag design), though not declared permanently closed.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=8`. **USD/JPY variant budget: 8 of 40 used, 32
remaining.**
