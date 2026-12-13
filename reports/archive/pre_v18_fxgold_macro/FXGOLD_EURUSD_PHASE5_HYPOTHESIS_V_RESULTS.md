# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis V Results: US 10Y-2Y Treasury Yield Curve Slope

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_V_PREREGISTRATION.md`. A direct cross-pair replication of USD/JPY
Hypothesis W.

## Result: **NOT SUPPORTED** — dev block a genuine correctly-signed near-miss, validation block WRONG-signed — a materially different failure shape from USD/JPY-W's own dev-fail/validation-pass pattern

## Gate 1 — Development block (2008-2021)

n=3,493. Primary 1-day horizon: **r=−0.0293, p=0.1732** — correctly signed (predicted negative) and a
genuine near-miss, though not close enough to α=0.05. Secondary horizons show a similar, consistent lean (10d:
p=0.1844, also correctly signed; 5d weaker at p=0.4652).

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

n=748. Primary 1-day horizon: **r=+0.0340, p=0.3716** — **wrong-signed**, not close to significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**.

## Interpretation

**A materially different failure shape from USD/JPY-W's own result on the identical construction**: USD/JPY-W
showed the track's now-familiar dev-fail/validation-pass pattern (dev p=0.3996 essentially flat, validation
p=0.0448 independently significant) — EUR/USD-V shows the reverse emphasis: a genuine, consistently-signed
near-miss on the much larger development block (p=0.1732, corroborated directionally by the 10-day secondary
horizon), followed by a validation block that reverses sign entirely. Neither pair's own result is decisive,
but the *pattern* itself does not replicate across pairs — USD/JPY's own validation-block significance is not
echoed here, and EUR/USD's own comparatively more consistent development-block lean is not echoed on USD/JPY
(which showed no meaningful dev-block signal at all, p=0.3996).

**Consistent with this track's own broader observation about the yield-curve-slope family's own likely
driver**: since USD/JPY-W's own validation-block signal was already read as most plausibly traceable to its
shared DGS10 component with Hypothesis A (which showed this same pattern on USD/JPY specifically), and since
EUR/USD-A (DGS10 alone) itself showed only a weak, underpowered signal on EUR/USD (not the pronounced
dev-fail/validation-pass shape USD/JPY-A showed), the absence of a comparable pattern here for EUR/USD-V is
broadly consistent with that reading — whatever drives USD/JPY's own family of yield-related dev-fail/
validation-pass results appears to be more USD/JPY-specific than a general property of the yield-curve-slope
construction itself.

**A GBP/USD version is named as the natural next step** to complete the 3-pair picture for this family, not
performed this round (RESEARCH_RULES.md 0.19).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=22`. **EUR/USD variant budget: 22 of 40 used, 18
remaining.**
