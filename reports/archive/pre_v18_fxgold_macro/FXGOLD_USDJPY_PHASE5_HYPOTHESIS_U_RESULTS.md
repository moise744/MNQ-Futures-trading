# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis U Results: Equity-Index Co-Movement (Unconditional Lead-Lag)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_U_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — dev block wrong-signed, a genuine near-miss in the opposite direction; validation essentially flat

## Gate 1 — Development block (2020-2023)

n=1,242 qualifying day-pairs. Correlation between MNQ's own daily return and USD/JPY's own forward 1-day
return: **r=−0.0825, p=0.0890**, CI=[−0.1853, +0.0099] — **wrong-signed** (predicted positive), a genuine
near-miss in the opposite direction — the CI narrowly contains zero, on the negative side.

**Gate 1 FAILS.**

## Gate 2 — Validation block (2024)

n=311. **r=+0.0056, p=0.8460**, CI=[−0.1541, +0.1807] — correctly signed but essentially exactly zero, no
relationship to speak of.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A decisively uninformative, mildly wrong-signed result for the unconditional/continuous version of the
equity-co-movement claim** — genuinely different from Hypothesis N's own extreme-tail-conditioned result
(which was correctly signed on both blocks, just underpowered). This is an informative contrast, not a
duplicate finding: the seed's own general "equities co-move with JPY crosses" framing does not appear to hold
as a simple, lagged, day-over-day linear correlation across the *entire* return distribution — if anything, the
development-block point estimate leans mildly the *wrong* way. Combined with Hypothesis N's own already-
disclosed result (a correctly-signed but weak relationship specifically at the extreme-selloff tail), the most
coherent reading across both hypotheses is that **whatever equity/USD-JPY co-movement exists in this data is
concentrated at genuine tail events (severe equity selloffs specifically triggering carry-unwind flows), not a
general, continuously-operating linear relationship** — the ordinary, day-to-day case shows no reliable
co-movement, and if anything a mild opposite lean. This is a reasonable, disclosed synthesis across the two
related hypotheses (RESEARCH_RULES.md 0.7 — an observation about the two results together, not a re-specification or
reopening of either one's own frozen disposition).

Not chased into a same-round follow-up — a same-day contemporaneous (rather than lagged) version of this
unconditional claim, or a cross-pair replication on EUR/USD/GBP/USD, are both named as legitimate, distinct
future candidates, not pursued this round.

## Variant budget

Logged via `engine/fxgold_usdjpy_variant_budget.py`, `trial_id=21`. **USD/JPY variant budget: 21 of 40 used, 19
remaining.**
