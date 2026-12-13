# MNQ Phase 5 — Hypothesis TTT Results: NOT SUPPORTED — Weak, Non-Significant Correlation, Stop Hit More Than Chance

**Result: NOT SUPPORTED.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_TTT_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_ttt_vwap_cross_momentum.py`. A real construction bug (holding window not actually
restricted to RTH, only the signal trigger was) was found and fixed during dry-run testing, before the real
trial ran — see script comments and §4 below.

## 1. Result

Dev block (2020-2023), frozen top-quartile cross_magnitude threshold (≥6.6376 points):

| Metric | Value |
|---|---|
| Total qualifying cross events (of all RTH VWAP crosses) | 4,294 |
| Qualifying (sequential, non-overlapping) trades | 1,074 |
| Gate 1 correlation (cross_magnitude vs. trade return, predicted POSITIVE) | r=+0.0329, p=0.5330 |
| Gate 2 (sequential, n=1074) mean edge | +0.3676 pts, p=0.6180, short of the 0.5pt floor |
| Stop-hit rate | 66.4% |

**Gate 1: correctly signed but weak, not remotely significant** (r=0.03, essentially no relationship). **Gate 2
is nominally positive but well short of both the materiality floor and any significance.** Per the pre-
registration, the validation block was correctly not touched.

## 2. Interpretation

No evidence that a decisive session-VWAP cross predicts short-horizon continuation. The 66.4% stop-hit rate —
meaningfully above the 50% a symmetric no-edge process would produce — suggests price frequently "tests back"
through VWAP shortly after a cross, a real and plausibly well-known intraday pattern (VWAP is watched closely
enough that a test-back is unsurprising), but this does not translate into a net positive trading edge given
how often it triggers the stop before any continuation materializes. Combined with Hypothesis SSS's own clean
null (raw volatility-expansion momentum) and the already-falsified Hypothesis L (VWAP-deviation reversion),
this closes out three genuinely distinct constructions around short-horizon MNQ momentum/reversion at 1-minute
resolution, none supported.

## 3. Disposition

Closed, NOT SUPPORTED per its own frozen rule. Not chased with a different threshold or holding horizon per
RESEARCH_RULES.md 0.7's discipline.

## 4. A real construction bug, found and fixed before the real trial ran

During dry-run testing (per this project's own "verify before a real/side-effect run" discipline), the initial
draft only restricted the *signal trigger* to RTH hours — the subsequent 10-minute holding window was checked
against the full session's own array bounds, not against RTH itself, meaning a small number of trades signaled
late in the RTH session could have held into the post-close settlement period, contradicting this trial's own
stated "RTH only" design. Caught on a 10-day dry run (30→28 signals once fixed) before the real trial was run
— the reported results above already reflect the corrected, RTH-only-holding construction throughout.

## 5. Variant budget

MNQ trial, spending 1 of 9 remaining. **MNQ track: 97 of 105 used, 8 remaining.**
