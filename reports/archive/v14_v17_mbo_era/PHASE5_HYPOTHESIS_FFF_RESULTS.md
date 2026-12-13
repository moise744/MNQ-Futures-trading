# MNQ Phase 5 — Hypothesis FFF Results: NOT SUPPORTED — Correctly-Signed, Cost-Clearing, But Underpowered on the Validation Block

**Result: NOT SUPPORTED under its own frozen decision rule — the validation-block correlation does not reach
significance (p=0.1580), though it is correctly signed, similar in magnitude to the dev block, and the
underlying trade still clears the cost floor.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_FFF_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_fff_breakeven_inflation_mnq.py`.

## 1. Result

| Block | n | r | p | Mean edge (pts) | vs. 2.0pt floor |
|---|---|---|---|---|---|
| Dev (2020-2023) | 350 | +0.2007 | 0.0000 | +42.08 | Clears |
| Validation (2024) | 52 | +0.2420 | **0.1580** | +35.76 | Clears |

**Gate 1 (dev correlation): PASS. Gate 2 (dev cost floor): PASS. Gate 3 (validation correlation): FAIL.**
Decision: **NOT SUPPORTED**, per the pre-registration's own frozen rule (Gate 3 requires p<0.05).

## 2. This is a power problem, not a sign or magnitude problem

The validation block's point estimate (r=+0.2420) is actually **larger** than the dev block's (+0.2007), and
correctly signed, and the mean edge (+35.76 pts) still clears the cost floor comfortably. The failure to reach
significance is explained entirely by the validation block's small sample: **only 52 qualifying days occurred
in all of 2024** (a single calendar year, versus 350 across the 4-year dev block), producing a wide confidence
interval (CI=[-0.0957, +0.4979]) that still spans zero. This is a materially different situation from a
result that reverses sign or collapses toward zero out-of-sample — those would be genuine falsifications; this
looks more like a real effect that a single-year validation window simply cannot resolve with confidence.

## 3. Disposition — closed per its own rule, not chased further

**Per RESEARCH_RULES.md 0.7's discipline against re-specifying after a near-miss, this is not retested with a
different split, threshold, or window.** The decision rule was frozen in advance specifically to prevent
exactly this kind of post-hoc adjustment. NOT SUPPORTED stands as the honest, disclosed result. If future
calendar time provides a larger post-dev-block sample (e.g., once 2025 is eventually available as more than a
reserved holdout, or in a future session with a fresh, larger out-of-sample window), this specific candidate
would be a reasonable candidate for RESEARCH_RULES.md 0.22's "data mismatch" reopening reason — a materially larger
validation sample is a different, not merely repeated, test. Not reopened now.

## 4. What this does and does not mean for the diagnostic that motivated it

The diagnostic that prompted this hypothesis (r=+0.2259, p=0.0000, n=430, run on the full unsplit 2020-2025
sample) is now understood more precisely: it was very likely dominated by the dev-block's own strong,
well-powered signal (n=350 of the diagnostic's 430 total qualifying days), with the thinner 2024-2025 tail
contributing supportive but individually inconclusive additional data. The diagnostic's own headline number
was never wrong, exactly — it just wasn't computed with the discipline (a genuine held-out test) needed to
call it validated. This is precisely why the pre-registration/split discipline exists.

## 5. Variant budget

MNQ trial, spending 1 of 3 held-in-reserve trials — explicitly owner-authorized. **MNQ track: 83 of 85 used,
2 remaining.**
