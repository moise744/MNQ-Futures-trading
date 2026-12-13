# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis Y Results: OLS Decomposition — Does Broad Dollar Strength Fully Explain EUR/USD's Own VIX Relationship?

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_Y_PREREGISTRATION.md`.

## Result: RESIDUAL OPPOSITE-DIRECTION EFFECT in BOTH blocks — a genuinely stable, cross-block-consistent finding, unlike USD/JPY-BB's own split result

## Gate 1 — Development block (2008-2021)

n=3,192. OLS: `eurusd_fwd_ret ~ const + vix_change + dxy_ret`.

- `vix_change` coefficient: **+0.000325, p=0.0000** — significant, and **positive**.
- `dxy_ret` coefficient: −0.874605, p=0.0000 (unsurprising — EUR/USD is quoted inversely to the dollar's own
  broad strength, so a strengthening dollar broad index mechanically corresponds to a falling EUR/USD).
- R²=0.3099.

**Outcome: RESIDUAL OPPOSITE-DIRECTION EFFECT.** Even after netting out the dollar's own broad move, EUR/USD
shows a statistically real *positive* residual sensitivity to VIX — i.e., EUR/USD does not fall as much as the
dollar's own broad strengthening alone would imply when VIX rises; if anything it is relatively resilient
beyond what pure dollar-strength predicts. This is the *opposite* of what a "EUR is a risk currency, sold
independently of dollar dynamics" story would predict (which would show a significant *negative* residual).

## Gate 2 — Validation block (2022-2024)

n=704.

- `vix_change` coefficient: **+0.000204, p=0.0135** — significant, and still **positive**, the same direction
  and a broadly similar magnitude to the development block's own result.
- `dxy_ret` coefficient: −0.969961, p=0.0000.
- R²=0.4634.

**Outcome: RESIDUAL OPPOSITE-DIRECTION EFFECT, confirmed in both blocks.** Unlike USD/JPY Hypothesis BB's own
result (which flipped from a significant residual in development to no residual at all in validation), EUR/USD
shows a stable, cross-block-consistent residual effect — significant, positive, and directionally identical in
both the development and validation blocks.

## Interpretation

**A genuinely different, more stable cross-block pattern than USD/JPY-BB's own split result.** EUR/USD's own
residual VIX sensitivity, once the dollar's own broad move is controlled for, is real, positive, and consistent
across both blocks — neither block shows evidence for EUR/USD-C's own originally-hypothesized "EUR is an
independent risk currency" story (which would require a significant *negative* residual); if anything, the
data leans the opposite way. **This resolves the disambiguation EUR/USD-C's own results explicitly left open**:
EUR/USD's own overall (mixed, non-decisive) relationship with VIX (Hypothesis C) does not reflect a EUR-
specific risk-currency effect once the general dollar-dominance channel (Hypothesis AA) is accounted for — and
the residual that remains, while real, points in the opposite direction from the classic risk-currency framing,
not toward it.

**Cross-pair comparison, disclosed but not chased further this round (RESEARCH_RULES.md 0.7)**: GBP/USD's own parallel
test (Hypothesis Y, same round) shows a similar-shaped result — significant positive residual on development,
with a validation-block point estimate nearly identical in magnitude but short of significance due to a smaller
effective sample. **Two of the three pairs (EUR/USD clearly, GBP/USD closely) show a stable, same-direction
residual effect, while USD/JPY alone shows an unstable, sign-flipping pattern between blocks** — consistent
with this track's now well-established finding that USD/JPY specifically behaves as an outlier during the
confirmed-anomalous 2022-2024 window in ways EUR/USD and GBP/USD do not.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=25`. **EUR/USD variant budget: 25 of 40 used, 15
remaining.**
