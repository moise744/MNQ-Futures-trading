# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis B Results: 2-Year Treasury Yield Changes (Near-Term Fed-Policy-Expectations Channel) as a Leading Indicator for EUR/USD

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_B_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — Gate 1 wrong-signed, not significant; Gate 2 correctly signed but a near-miss

## Gate 1 — Development block (2008-2021), primary 1-day horizon

n=3,344, r=+0.0272, p=0.2532 — wrong-signed (predicted negative) and not remotely significant. Secondary
horizons mixed: 5-day correctly signed but weak (r=−0.0098, p=0.6276); 10-day correctly signed and a mild
near-miss (r=−0.0207, p=0.2556) — no horizon clears significance.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024), reported for transparency

n=715, r=−0.0786, p=0.0560 — correctly signed and a genuine near-miss, just short of α=0.05. Secondary horizons
do not corroborate: 5-day wrong-signed (r=+0.0429, p=0.1632), 10-day essentially flat (r=+0.0053, p=0.8528).

**Gate 2 FAILS** (per the frozen rule, this is moot regardless since Gate 1 already failed, but reported in
full per this track's own transparency standard).

## Interpretation

**Directly contrasted with USD/JPY Hypothesis B** (the identical DGS2 construction on a different pair,
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_B_RESULTS.md`, itself a clean null on both gates in both directions):
EUR/USD-B shows a **different failure shape** — a flatly wrong-signed, non-significant development block,
but a validation-block near-miss in the *correct* direction, unsupported by either secondary horizon. This is
weaker and less consistent evidence than either of the two prior "dev-fails/validation-passes" patterns already
flagged for USD/JPY (Hypotheses A and D, both of which had a *significant*, not merely near-miss, validation
result) — the 1-day validation-block near-miss here does not corroborate across the 5-day or 10-day horizons
the way A's and D's did, and is exactly the kind of single-horizon near-miss this project's own discipline
(RESEARCH_RULES.md 0.7) treats as noise unless independently replicated, not as an emerging pattern.

**Cross-pair comparison table (all four "yield/oil vs. FX pair" hypotheses tested so far):**

| Hypothesis | Predictor | Pair | Dev (1d) | Val (1d) | Disposition |
|---|---|---|---|---|---|
| USDJPY-A | DGS10 | USD/JPY | r=−0.0009, p=0.9648 (null) | r=+0.0922, p=0.0252 (sig, correct sign) | NOT SUPPORTED |
| USDJPY-B | DGS2 | USD/JPY | r=−0.0290, p=0.2572 (null) | r=+0.0307, p=0.4648 (null) | NOT SUPPORTED |
| USDJPY-D | Oil (WTI) | USD/JPY | r=−0.0326, p=0.0776 (wrong-sign near-miss) | r=+0.1137, p=0.0008 (sig, correct sign) | NOT SUPPORTED |
| EURUSD-A | DGS10 | EUR/USD | r=−0.0052, p=0.8100 (null, correct sign) | r=−0.0617, p=0.1860 (null, correct sign) | NOT SUPPORTED |
| EURUSD-B | DGS2 | EUR/USD | r=+0.0272, p=0.2532 (wrong-sign null) | r=−0.0786, p=0.0560 (near-miss, correct sign) | NOT SUPPORTED |

**A useful negative-evidence point for the broader "shared 2022-2024 dollar-trend artifact" question raised by
USD/JPY-D**: if a single dominant multi-year dollar-strength regime were mechanically producing significant
validation-block correlations for almost any USD-associated predictor, EUR/USD-B's own validation-block result
would be expected to land closer to USD/JPY-A's and USD/JPY-D's own clearly-significant results, not stop at a
p=0.0560 near-miss with no secondary-horizon corroboration. This is weak, indirect evidence *against* a
uniformly mechanical trend artifact (a genuinely mechanical artifact would likely show up more uniformly across
similarly-constructed predictor/pair combinations) — consistent with, though not decisive confirmation of, the
CPCV diagnostic's own finding that USD/JPY-A's validation-block signal is comparatively fragile while USD/JPY-D's
is comparatively more path-stable (`reports/FXGOLD_USDJPY_PHASE10_HYPOTHESIS_AD_CPCV_VALIDATION_BLOCK.md`).
**Not chased further this round** (RESEARCH_RULES.md 0.7) — a future CPCV diagnostic on EUR/USD-B's own validation block
would be a legitimate budget-free follow-up, named here as a candidate, not performed in this session.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=2`. **EUR/USD variant budget: 2 of 40 used, 38
remaining.**
