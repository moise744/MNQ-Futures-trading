# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis K Results: Monday Day-of-Week Effect

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5. Tested exactly as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_K_PREREGISTRATION.md`.

## Result: **NOT SUPPORTED** — an essentially exact-zero clean null on the development block, a materially cleaner failure shape than USD/JPY-Q's own near-miss

## Gate 1 — Development block (2008-2021)

729 Monday trading days, mean daily return = −0.000063; 3,639 Tuesday-Friday days, mean = −0.000057.
Difference (Monday − Tue-Fri) = **−0.000006, p=0.9988** — correctly signed (predicted negative) but the two
groups' means are essentially identical, a decisive null, not a near-miss of any kind.

**Gate 1 FAILS**, decisively.

## Gate 2 — Validation block (2022-2024)

157 Monday days, mean = +0.000109; 781 Tuesday-Friday days, mean = −0.000142. Difference = **+0.000252,
p=0.3304** — wrong-signed but not remotely close to significance.

**Gate 2 FAILS.** Overall: **NOT SUPPORTED**, per the frozen decision rule.

## Interpretation

**A materially cleaner, more decisive null than USD/JPY-Q's own result.** USD/JPY-Q showed a genuine dev-block
near-miss in the predicted direction (p=0.1736) before reversing in validation (itself a near-miss, p=0.0612)
— a pattern of noisy but non-trivial point estimates in both blocks. EUR/USD's own development-block point
estimate, by contrast, is essentially exactly zero (−0.000006, over 1,000× smaller in magnitude than USD/JPY-Q's
own dev-block estimate of −0.000294) — there is no meaningful Monday/Tuesday-Friday asymmetry to speak of in
EUR/USD's own 14-year development sample.

**Cross-pair picture, two of three pairs tested so far**: neither USD/JPY nor EUR/USD shows a real Monday
effect — USD/JPY via a noisy sign-flip, EUR/USD via a flat, essentially non-existent gap. Combined with this
project's own repeated finding that the corpus's specific "Monday sells off, Tuesday rallies" observation was
made in an equity-index context (not FX), this is consistent with — though does not by itself conclusively
establish — the classic academic weekend-effect literature simply not describing modern major-pair FX behavior
well, at least not at this simple full-Monday-vs-rest resolution. A GBP/USD replication is named as the natural
next step to complete a three-pair picture before drawing any broader conclusion (RESEARCH_RULES.md 0.7 — not chased
further within this same round).

## Variant budget

Logged via `engine/fxgold_eurusd_variant_budget.py`, `trial_id=11`. **EUR/USD variant budget: 11 of 40 used, 29
remaining.**
