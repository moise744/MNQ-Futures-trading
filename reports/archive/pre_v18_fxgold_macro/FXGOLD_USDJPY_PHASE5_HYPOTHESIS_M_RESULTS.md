# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis M Results: Turn-of-Month Effect

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_M_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block a weak near-miss in the predicted direction; validation reverses sign

## Gate 1 — Development block (2008-2021)

672 turn-of-month days (mean daily return = +0.000240), 3,689 mid-month days (mean = −0.000036). Difference =
+0.000276, p=0.1680 — correctly signed (predicted positive) but not significant, CI=[−0.000136, +0.000759]
comfortably contains zero.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

144 turn-of-month days (mean = −0.000313), 794 mid-month days (mean = +0.000449). Difference = −0.000762,
p=0.1492 — **wrong-signed**, a similarly-sized (in p-value terms) near-miss but in the opposite direction from
the development block's own lean.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A clean, if unremarkable, null with a genuine within-hypothesis sign flip between blocks** — the development
block leans weakly toward the predicted direction, the validation block leans weakly the opposite way, neither
reaching significance. This is a materially different failure shape from Hypothesis E's own April-seasonality
result (which cleanly rejected on the development block, then showed a nominally significant but small-sample
validation-block result in the predicted direction) — here there is no clear sign consistency in either
direction across the two blocks, consistent with genuine noise around a true null effect rather than a real
but underpowered signal.

**Consistent with the pre-registration's own disclosed uncertainty about the underlying mechanism** (§2: no
crisp, established directional theory for FX specifically, unlike the better-documented equity-index
turn-of-month literature) — this result offers no positive evidence that the classic equity-market
turn-of-month pattern transfers to USD/JPY. Not chased into a follow-up this round (RESEARCH_RULES.md 0.7).

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=13`. **USD/JPY variant budget: 13 of 40 used,
27 remaining.**
