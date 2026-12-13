# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis A Results: 10-Year Treasury Yield Changes as a Leading Indicator for EUR/USD

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_A_PREREGISTRATION.md`. Data audited in
`reports/FXGOLD_EURUSD_PHASE2_CORPUS_AUDIT_AND_SPLIT_DESIGN.md`.

## Result: **NOT SUPPORTED** — correctly signed throughout, but underpowered on both gates

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=3,344, r=−0.0052, p=0.8100 — correctly signed (negative, as predicted) but essentially no relationship at
the primary horizon. Secondary horizons show a **strengthening, correctly-signed pattern with distance**:
5-day r=−0.0197 (p=0.3000), 10-day r=−0.0346 (**p=0.0780**, a genuine near-miss, not treated as passing per the
frozen 1-day-primary decision rule).

**Gate 1 FAILS** (not significant at the pre-registered primary horizon).

## Gate 2 — Validation block (2022-2024), reported for transparency

n=715, r=−0.0617, p=0.1860 — correctly signed, materially larger point estimate than the development block's
own 1-day figure, but still not significant. Secondary horizons: 5-day wrong-signed (r=+0.0448, p=0.2260),
10-day essentially null (r=−0.0083, p=0.8556).

**Gate 2 FAILS.**

## Interpretation

A genuinely different failure pattern from any of the three USD/JPY hypotheses already tested on this
track: not a decisive null (like B), not wrong-signed (like C), and not a validation-block-only significant
effect (like A) — this is a **consistently correctly-signed but underpowered** result, at both the 1-day
primary horizon and (mostly) at the secondary horizons. The 10-day development-block near-miss (p=0.078) and
the validation block's own larger 1-day point estimate are both suggestive, but neither clears the
pre-registered significance bar, and per RESEARCH_RULES.md 0.7's discipline this is reported as NOT SUPPORTED without
softening — a near-miss is disclosed honestly as a near-miss, not treated as a partial pass.

**Comparison across the track's first four hypotheses**, disclosed for context:

| | USD/JPY A (DGS10) | USD/JPY B (DGS2) | USD/JPY C (VIX) | EUR/USD A (DGS10) |
|---|---|---|---|---|
| Dev 1d | null (p=0.96) | wrong-signed (p=0.26) | **wrong-signed, p=0.0000** | correct sign, null (p=0.81) |
| Val 1d | **correct+significant (p=0.025)** | weak (p=0.46) | wrong-signed (p=0.54) | correct sign, weak (p=0.19) |

No single US-macro-variable-alone construction has cleared both gates for either pair tested so far. This is
disclosed plainly as an honest, informative run of negative/marginal results across the track's first four
trials, consistent with how genuine research proceeds — most candidates are expected to fail, and this mirrors
the MNQ and XAU/USD tracks' own early hypothesis-testing history.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=1`. **EUR/USD variant budget: 1 of 40 used, 39
remaining.**
