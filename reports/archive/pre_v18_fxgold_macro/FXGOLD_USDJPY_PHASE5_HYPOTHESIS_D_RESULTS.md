# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis D Results: Oil Price Changes as a Leading Indicator for USD/JPY

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_D_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 wrong-signed near-miss; Gate 2 strongly significant and correctly signed

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=3,378, r=−0.0326, p=0.0776 — a genuine near-miss, but **wrong-signed** (predicted positive). Secondary
horizons weak and inconsistent (5-day: r=−0.0065, p=0.6496; 10-day: r=+0.0103, p=0.5280).

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), reported for transparency

n=715, r=+0.1137, **p=0.0008** — strongly significant AND correctly signed. Secondary horizons also correctly
signed and mostly significant (5-day: r=+0.0755, p=0.0368; 10-day: r=+0.0631, p=0.0772, a near-miss).

## Interpretation — a recurring cross-hypothesis pattern flagged explicitly, with an important methodological
caution

**This is the SECOND USD/JPY hypothesis (after Hypothesis A) whose development block fails/is wrong-signed
while its validation block (2022-2024) shows a real, correctly-signed, significant effect** — this time with
an even stronger validation-block result (p=0.0008 vs. Hypothesis A's own p=0.0252). Two genuinely different
predictor variables (10-year Treasury yield changes and WTI oil price changes) both show this identical
regime-split pattern.

**A methodological caution, stated explicitly rather than treated as accumulating independent confirmations**:
2022-2024 was a genuinely unusual macro period — the US dollar experienced one of its strongest multi-year
appreciation runs in decades (driven by aggressive Fed hiking, a global energy-price shock, and broad
risk-aversion), and USD/JPY itself trended strongly and persistently higher across nearly the entire window
(roughly 115 → 160). **A single dominant multi-year trend within a validation block can make almost any
variable that is directionally associated with "things that accompanied dollar strength" (rising yields,
rising oil, and plausibly many others) appear to have forward-predictive power, even if the true relationship
is closer to shared co-movement with one overriding macro regime than genuine day-to-day forecasting
content.** This is exactly the kind of pattern this project's own MNQ-track methodology (CPCV, path-stability
diagnostics) was built to distinguish from a genuine, regime-general edge — and it has not yet been checked
here. **This finding is reported honestly as NOT SUPPORTED per the frozen decision rule** (Gate 1 failed), and
the cross-hypothesis pattern is flagged explicitly as a signal that any future hypothesis showing a
2022-2024-concentrated effect should be treated with real skepticism about trend-driven spurious correlation,
not treated as a promising accumulating pattern to chase.

**Per RESEARCH_RULES.md 0.7's discipline against re-specifying after seeing a result, no follow-up (e.g., a
"2022-2024 regime dummy" or trend-adjusted version of either A or D) is tested in this same session.** A
well-motivated future diagnostic — CPCV/path-stability analysis of the validation-block correlation, and/or a
version of these hypotheses that first de-trends the FX series or conditions on realized volatility rather than
using raw returns — is named explicitly here as a legitimate next step, budget-free per this project's own
established precedent (e.g. MNQ Hypothesis XXX's own CPCV robustness diagnostic), not a new hypothesis trial.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=4`. **USD/JPY variant budget: 4 of 40 used, 36
remaining.**
