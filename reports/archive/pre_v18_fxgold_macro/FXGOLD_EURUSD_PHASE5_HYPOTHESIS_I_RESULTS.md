# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis I Results: Equity-Selloff Risk-Currency Barometer

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_I_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev-block genuine near-miss in the predicted direction, validation reverses sign

## Gate 1 — Development block (2020-2023)

Using the frozen MNQ selloff threshold reused from USD/JPY-N (−0.015793): 125 qualifying extreme-selloff days
out of 1,242 total (identical qualifying set to USD/JPY-N's own, since the threshold is a pure property of MNQ
data). Mean forward EUR/USD 1-day return following a selloff day: −0.000498; following an ordinary day:
+0.000040. Difference = −0.000538, p=0.2052 — correctly signed (predicted negative) and, notably, a
**materially larger point estimate than USD/JPY-N's own comparable dev-block result** (−0.000205), though still
short of significance. CI=[−0.001516, +0.000359] contains zero.

**Gate 1 FAILS**, a genuine near-miss rather than a decisive rejection.

## Gate 2 — Validation block (2024), same frozen threshold

17 qualifying extreme-selloff days out of 311 total (identical count to USD/JPY-N's own validation sample, same
threshold). Difference = **+0.000903, p=0.0916** — **wrong-signed** (predicted negative) and itself a near-miss
in the opposite direction from the development block's own lean.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A within-hypothesis sign flip between blocks** — the development block leans toward the predicted direction
(a genuine near-miss, p=0.2052, and a noticeably stronger point estimate than USD/JPY-N's own comparable dev
result), while the validation block reverses to the opposite direction, itself also a near-miss (p=0.0916).
This is the same qualitative failure shape already seen in USD/JPY Hypothesis M (turn-of-month effect) — a
plausible-direction dev lean that does not survive into validation, rather than a clean, decisively wrong-signed
rejection.

**A genuinely informative contrast with USD/JPY-N**: EUR/USD's own dev-block point estimate for the identical
MNQ-selloff-day classification is more than double USD/JPY-N's own (−0.000538 vs. −0.000205) — weak, indirect
evidence that a risk-currency/flight-to-USD-safety mechanism may have somewhat more traction for EUR/USD than a
carry-funding-unwind mechanism does for USD/JPY, though neither clears significance and the validation-block
reversal here is a real caution against reading too much into the dev-block comparison alone. Per RESEARCH_RULES.md 0.7,
this is disclosed as-is and not chased into a same-round follow-up (e.g., a more extreme selloff threshold, or a
same-day contemporaneous construction) — both remain legitimate, distinct future candidates. A GBP/USD version
of this same replication (mirroring both N and this hypothesis) is named as the natural next step to complete a
three-pair picture for this mechanism family, not performed this round.

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=9`. **EUR/USD variant budget: 9 of 40 used, 31
remaining.**
