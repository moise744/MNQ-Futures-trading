# Phase 5 — Hypothesis UU Results: The Monday Effect Is RTH-Specific, Not Pre-Market — RTH Component SUPPORTED

**Result: RTH component SUPPORTED (dev block); pre-market component clean null.** Executed exactly as
pre-registered in `reports/PHASE5_HYPOTHESIS_UU_PREREGISTRATION.md`. Full console output and script:
`scripts/phase5_hypothesis_uu_monday_premarket_vs_rth.py`. Identity check passed exactly: 205/205 days'
`premarket + rth + postmarket` components reproduced RR's own `session_component` bit-for-bit.

## 1. Result, 2020–2023 development block (primary, pre-registered test)

| Component | n | mean | p (one-sided, positive) | Decision (frozen rule) |
|---|---|---|---|---|
| Pre-market (Sunday reopen → 09:30 ET) | 205 | −1.72 pt | 0.8336 | NOT SUPPORTED |
| **RTH (09:30–16:00 ET)** | 205 | **+25.82 pt** | **0.0072** | **SUPPORTED** |
| Post-market (16:00 ET → Monday close), descriptive only | 205 | +9.35 pt | 0.0270 | not gated |

**This is the clearest mechanistic result of the entire PP→QQ→RR→UU Monday-effect thread.** The pre-market/
overnight portion of Monday (the Sunday-evening reopen through the 09:30 ET RTH open) contributes essentially
nothing — the point estimate is not just small, it is slightly *negative*, and nowhere near significant
(p=0.83). Virtually the entire effect lives within ordinary RTH hours, and the RTH-only component's own p-value
(0.0072) is comparable in strength to RR's own pooled session-component result (p=0.0084), despite testing a
narrower window — consistent with the pre-market noise actively diluting, not contributing to, the pooled
session-level result.

## 2. 2024 validation block (descriptive re-slice — already-used data, not a fresh OOS test)

| Component | n | mean | p |
|---|---|---|---|
| Pre-market (2024) | 52 | +11.50 pt | 0.5510 |
| RTH (2024) | 52 | +20.28 pt | 0.2830 |

Explicitly disclosed per this thread's own established practice: 2024 has now been examined by QQ, RR, and this
trial — not fresh evidence. The RTH component remains the larger, more consistent of the two sub-components
(+20.28 vs +11.50), matching the dev-block pattern qualitatively, though neither individually clears
significance at this reduced (n=52) sample size — the same power loss from repeated re-slicing already seen in
RR's own validation-block check.

## 3. Interpretation and why this matters more than another p-value

**Statistical evidence, stated precisely**: on the development block, the Monday effect is concentrated
specifically and cleanly within RTH hours, with no material contribution from the overnight/pre-market portion.
This is the single most operationally useful finding to emerge from this whole thread — not because the p-value
is the strongest (RR's own pooled result was comparable), but because it directly answers RESEARCH_RULES.md 0.23's own
question for the MNQ track's *final deployed* strategy: **an RTH-only, intraday design would not be leaving the
effect's overnight portion on the table, because there essentially isn't one.** This is qualitatively different
from H_S's own 5-day-hold situation, where the raw edge's own natural timeframe genuinely spans multiple
sessions — here, the natural timeframe of whatever this effect is appears to already BE intraday.

**Still not elevated to a validated edge**, for the same reason as every other step in this thread: the dev-block
result, however clean, is not independent of the data that produced the original PP observation, and the 2024
re-slice — now examined a third time — does not itself independently confirm at α=0.05. The honest, final
characterization of this entire thread (PP→QQ→RR→UU): a real, materially large, mechanistically well-understood
(RTH-session-specific, not gap- or overnight-driven) Discovery-phase pattern that has not yet independently
cleared this project's own significance bar on data not already touched by an earlier step in the same chain.

## 4. Disposition

**Per this hypothesis's own pre-registration, this is deliberately the LAST planned trial on the Monday-effect
thread this session** — a further sub-decomposition (e.g., splitting RTH further into morning/afternoon) would
begin to seriously erode this thread's own remaining degrees of freedom, and every available slice of the
2020–2023/2024 sample has now been examined between one and three times. The thread is closed for this session,
banked as this continuation's best Discovery-phase finding, with a materially clearer mechanistic
characterization than it had after RR alone.

## 5. Variant budget

Trial logged: `hypothesis_id="H_UU_monday_premarket_vs_rth"`, trial_id 75, phase 5. Genuine MNQ trial count now
**72 of 75, 3 remaining.**
