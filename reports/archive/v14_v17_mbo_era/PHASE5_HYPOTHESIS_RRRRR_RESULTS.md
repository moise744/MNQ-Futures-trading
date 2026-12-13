# Phase 5 — Hypothesis RRRRR Results: G10-Only Dollar Sub-Index (DTWEXAFEGS) Same-Day Effect on MNQ —
Component-Composition Sensitivity Test

**Result: NOT SUPPORTED — dev block passed cleanly, validation block failed on power, not on sign or
magnitude. A materially different, more reassuring outcome than the FX & XAU/USD track's own comparable
G10-vs-broad-index comparison (which found a sign reversal).** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_RRRRR_PREREGISTRATION.md`. One environment/import bug (a missing `sys.path`
insertion) was caught and fixed before any real-data result was seen — the first run crashed with
`ModuleNotFoundError` before reaching the self-test or real data, fixed per RESEARCH_RULES.md 0.7's explicit
allowance for pre-result bug fixes. Full script:
`scripts/phase5_hypothesis_rrrrr_dtwexafegs_g10_dollar_mnq.py`.

## 1. What was tested

Whether MNQ's own already-validated same-day dollar-strength relationship (Hypothesis JJJ, using the Federal
Reserve's *broad* trade-weighted dollar index DTWEXBGS) holds, weakens, or reverses once tested against the
Fed's own *G10-only* "Advanced Foreign Economies" dollar sub-index (DTWEXAFEGS, excluding every
emerging-market currency) — a single-variable change from JJJ's own already-frozen construction, motivated
directly by the FX & XAU/USD track's own disclosed finding that an analogous broad-vs-G10-only index swap
(DTWEXBGS vs. DXY, for Hypothesis AA's own VIX relationship) *reversed* the sign of an otherwise-robust
result there.

## 2. Result

| Gate | n | r | p | Mean edge | vs. 2.0pt floor |
|---|---|---|---|---|---|
| **Gate 1 (dev 2020-2023)** | 995 | **−0.2363** | **0.0000** | +33.6809pt | CLEARS |
| **Gate 2 (dev cost floor)** | — | — | — | (same as above) | **PASS** |
| **Gate 3 (validation 2024)** | 249 | **−0.0959** | **0.1870** | +23.4127pt | CLEARS |

Gates 1 and 2 both PASSED cleanly. Gate 3 (validation) correctly signed and with a mean edge that still
clears the materiality floor, but the correlation itself falls short of significance (p=0.1870) — a
power/magnitude shortfall, not a sign reversal.

## 3. Interpretation

**MNQ's own dollar-strength relationship is directionally robust across both the broad (DTWEXBGS, JJJ) and
G10-only (DTWEXAFEGS, this trial) index constructions — genuinely different from the FX & XAU/USD track's own
comparable experience, where the analogous swap reversed a relationship's sign entirely.** Both the dev-block
correlation (r=−0.2363 here vs. JJJ's own r=−0.2991) and the validation-block correlation (r=−0.0959 here vs.
JJJ's own r=−0.1793, independently significant there) point the same direction and are of comparable
magnitude, just consistently somewhat weaker — most plausibly because DTWEXAFEGS's own smaller currency
basket carries more idiosyncratic noise per unit of "true" dollar-strength signal than the broader DTWEXBGS
index, diluting statistical power rather than indicating a different underlying relationship. **This is a
genuinely informative negative result for the component-composition-sensitivity question specifically**: it
argues against JJJ's own strong finding being substantially an emerging-market-currency-specific artifact —
if it were, removing the EM component should have weakened or reversed the relationship far more than it
actually did.

## 4. Disposition and next steps

**H_RRRRR is closed** at this specification. It does not reopen or diminish JJJ's own frozen disposition
(RESEARCH_RULES.md 0.7/0.22) — JJJ's own broad-index finding remains the primary, most statistically robust version
of this relationship on MNQ. Given the now-critically scarce remaining budget, no further dollar-index
variant (e.g., a differently-weighted or region-specific sub-index) is well-motivated absent a materially new
angle (RESEARCH_RULES.md 0.21).

## 5. Variant budget

1 trial logged (`H_RRRRR_dtwexafegs_g10_dollar_mnq`, phase 5, `dev_2020_2023_then_validation_2024`).
**Cumulative count: 147/155.**
