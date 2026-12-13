# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis Q Results: Monday Day-of-Week Effect

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_Q_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev-block near-miss in the predicted direction; validation reverses sign, itself a near-miss the other way

## Gate 1 — Development block (2008-2021)

727 Monday trading days, mean daily return = −0.000238; 3,634 Tuesday-Friday days, mean = +0.000056.
Difference (Monday − Tue-Fri) = −0.000294, p=0.1736 — correctly signed (predicted negative) but not
significant, CI=[−0.000748, +0.000132] contains zero.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2022-2024)

157 Monday days, mean = +0.001037; 781 Tuesday-Friday days, mean = +0.000190. Difference = **+0.000847,
p=0.0612** — **wrong-signed** (predicted negative), and itself a genuine near-miss in the opposite direction
from the development block's own lean, close to the α=0.05 bar but on the wrong side of the prediction.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A within-hypothesis sign flip between blocks, structurally similar to Hypothesis M's own turn-of-month
result** — the development block leans weakly toward the predicted direction (a genuine near-miss, not a clean
rejection), while the validation block reverses to the opposite direction, itself also a near-miss. This is
the second calendar hypothesis in this track (after M) to show this specific "both blocks near-miss but in
opposite directions" failure shape, rather than either a clean null or a decisive wrong-signed rejection —
consistent with genuine noise around a true null effect for USD/JPY specifically, rather than a real but
underpowered signal.

**Consistent with the pre-registration's own disclosed uncertainty about the underlying mechanism** (§1 — the
classic academic weekend-effect literature offers several competing, unresolved explanations, and this
project's own source corpus made its specific Monday/Tuesday observation in an equity-index context, not FX)
— this result offers no positive evidence that the classic weekend/Monday effect, or the corpus's own
equity-specific Monday-weakness observation, transfers to USD/JPY. Not chased into a follow-up this round
(RESEARCH_RULES.md 0.7) — a cross-pair replication on EUR/USD or GBP/USD, or the mirror "Turnaround Tuesday"
afternoon-rebound-specific construction (rather than a full-Monday-vs-rest comparison), are both named as
legitimate, distinct future candidates.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=17`. **USD/JPY variant budget: 17 of 40 used, 23
remaining.**
