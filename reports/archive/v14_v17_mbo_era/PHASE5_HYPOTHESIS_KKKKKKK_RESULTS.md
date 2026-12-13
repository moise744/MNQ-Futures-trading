# Phase 5 — Hypothesis KKKKKKK Results: NOT SUPPORTED — a Genuine, Correctly-Signed Near-Miss, Not a Collapse

**Frozen pre-registration**: `reports/PHASE5_HYPOTHESIS_KKKKKKK_PREREGISTRATION.md`. Nothing in this construction was adjusted after seeing any result (RESEARCH_RULES.md 0.7/0.20).

## Result

`scripts/phase5_hypothesis_kkkkkkk_www_fast_approach_bollinger.py`.

| Gate | Block | n | mean pts | p | Outcome |
|---|---|---|---|---|---|
| 1/2 | Dev (2020-2023) | 4,748 | +0.6175 | 0.0000 | **PASS** (clears both significance and the 0.5pt materiality floor) |
| 3 | Validation (2024, genuinely blind, frozen dev threshold) | 1,345 | +0.3729 | 0.3068 | **FAIL** (correctly signed, but short of both significance and the materiality floor) |

**Overall: NOT SUPPORTED**, per the frozen three-gate rule, stated plainly.

## Interpretation — a genuine near-miss, not a collapse or a reversal

Unlike several other candidates this session (H_WWWWW, the closing-pattern-only screen), the validation-block result here is **correctly signed and does not collapse toward zero or reverse** — it retains roughly 60% of the dev-block point estimate (+0.6175pt → +0.3729pt) on a real, non-thin sample (n=1,345, comparable in scale to the dev-block subset relative to the shorter validation window). The shortfall against significance/materiality is attributable to genuine attenuation between blocks, not an unstable or spurious dev-block artifact.

This directly parallels the already-disclosed year-by-year pattern from the Discovery-phase screen (`reports/WWW_SPEED_OF_APPROACH_EVIDENCE_GATHERING.md`): 2022 carried the strongest dev-block signal (mean=+1.05pt, p=0.004), with 2023 already weak/wrong-signed (mean=−0.13pt, p=0.664) even within the dev block itself. The validation block's own weaker 2024 result is consistent with — not contradicting — a signal whose own strength was already fading toward the end of the dev block, rather than a signal that worked throughout dev and then suddenly broke in 2024.

## What this closes and what it leaves open

This closes the "speed of approach" conditioning idea as tested on H_WWW's own exact Bollinger construction with a 5-minute lookback and a top-tercile threshold — a well-motivated, disciplined attempt that came closer to clearing every gate than any prior variant in this signal family (WWW itself missed the materiality floor outright; XXX, the ATR-stop variant, missed it by 0.007pt; this filtered variant cleared both dev gates decisively but fell short only on validation). Per RESEARCH_RULES.md 0.7, the lookback window (5 minutes) and threshold (top tercile) are NOT adjusted or re-tried in response to this specific validation shortfall — a materially different lookback window or a continuous (rather than tercile-binned) speed measure would each be a genuinely new, distinct hypothesis variant, not pursued in this same trial.

## Disposition

NOT SUPPORTED. Does not reopen H_WWW's or H_XXX's own already-closed dispositions (RESEARCH_RULES.md 0.22). **MNQ variant budget: 192 of 205 used, 13 remaining.**
