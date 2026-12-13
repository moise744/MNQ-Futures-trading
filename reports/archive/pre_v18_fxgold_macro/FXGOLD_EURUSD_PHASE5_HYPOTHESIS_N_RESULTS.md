# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis N Results: Equity-Index Co-Movement (Unconditional Lead-Lag)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_N_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block cleanly SIGNIFICANT, but validation reverses sign, a genuinely different (and more concerning) failure shape than USD/JPY-U's own result

## Gate 1 — Development block (2020-2023)

n=1,242. Correlation between MNQ's own daily return and EUR/USD's own forward 1-day return: **r=+0.0805,
p=0.0170**, CI=[+0.0120, +0.1506] — correctly signed (predicted positive) and **cleanly significant**, the
opposite of USD/JPY-U's own dev-block result (which was wrong-signed).

**Gate 1 PASSES.**

## Gate 2 — Validation block (2024)

n=311. **r=−0.1105, p=0.0650**, CI=[−0.2435, +0.0051] — **wrong-signed**, and itself a near-miss in the
opposite direction from the development block's own significant result.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A genuinely different, and more concerning, failure shape than USD/JPY-U's own result for the identical
construction.** USD/JPY-U showed a weak, wrong-signed development block and an essentially-flat validation
block — a fairly benign "no real relationship" pattern. EUR/USD-N, by contrast, shows a **cleanly significant
development-block correlation that reverses sign in validation** — a materially more concerning pattern, since
it suggests the dev-block "signal" may itself be a regime-specific or spurious artifact of the particular
2020-2023 window (a period dominated by the COVID crash/recovery and the 2022 rate-hiking cycle, both already
independently documented elsewhere in this track as unusually anomalous macro periods) rather than a stable,
generalizable relationship.

**Combined picture across both pairs tested for this unconditional construction so far**: USD/JPY-U (wrong-
signed dev, flat validation) and EUR/USD-N (correctly-signed-and-significant dev, wrong-signed validation) show
two different, both discouraging, failure modes — neither pair provides positive, validation-confirmed evidence
for seed #51's own general claim. A GBP/USD replication is named as the natural next step to complete a
three-pair picture, though the balance of evidence across the two pairs tested so far already leans toward this
being an unstable or non-existent unconditional relationship — distinct from USD/JPY Hypothesis N's own
(the extreme-tail-*conditioned* equity-selloff hypothesis, not this unconditional one) weak-but-consistently-
correctly-signed result. Not chased into a same-round follow-up (RESEARCH_RULES.md 0.7).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=14`. **EUR/USD variant budget: 14 of 40 used, 26
remaining.**
