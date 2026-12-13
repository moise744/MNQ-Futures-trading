# Phase 5 — Hypothesis YYYYY Results: Total Early Move (Overnight Gap + Opening Window) Predicting Continuation

**Result: NOT SUPPORTED — a genuine near-miss on both gates, correctly signed throughout (no sign reversal),
tested at the largest statistical power of any directional candidate this session.** Executed exactly as
pre-registered in `reports/PHASE5_HYPOTHESIS_YYYYY_PREREGISTRATION.md`; no threshold or definition was
adjusted after seeing the validation-block result. Full script:
`scripts/phase5_hypothesis_yyyyy_total_early_move_continuation_mnq.py`.

## 1. What was tested

Whether MNQ's own total early move (the overnight gap plus the opening 30-minute window's own move, combined
into one continuous, full-sample predictor) predicts continuation into the rest of the RTH day.

## 2. Result

| Gate | n | r | p (r>0 required) |
|---|---|---|---|
| **Gate 1 (dev, already examined during Discovery)** | 1,029 | **+0.0518** | 0.0967 — FAIL |
| **Gate 2 (validation, genuinely blind)** | 258 | **+0.0338** | 0.5887 — FAIL |

**Both gates correctly signed** (positive, matching the predicted continuation direction) — **neither
reversed sign**, matching the pattern already established by H_UUUUU and H_XXXXX rather than the sign-reversal
pattern of H_VVVVV and H_WWWWW. Gate 1 is a near-miss exactly as disclosed in advance (p=0.0967). Gate 2 uses
the full, unshrunk validation sample (n=258, the largest of any directional candidate tested this session,
since this construction uses no subsetting or threshold classification) — this is genuinely informative: the
point estimate itself attenuated from dev to validation (r=+0.0518 → r=+0.0338), not merely lost significance
due to a small sample the way H_UUUUU's or H_XXXXX's own subset-conditioned validation blocks did.

## 3. Interpretation

**Overall NOT SUPPORTED per the frozen two-gate rule.** This is a materially different, more informative
failure shape than a power-limited near-miss: with the largest available validation sample of any candidate
this session, the effect still falls well short of significance, and its own point estimate shrank rather than
held steady or strengthened. The most honest reading: whatever small, consistent lean exists in this
construction (correctly signed across all four dev years per the pre-registration's own §2, and still
correctly signed on 2024) is genuinely weak — likely too weak to be practically tradable even if it reflects
some small underlying truth, rather than being either a spurious dev-block artifact (H_VVVVV's own pattern) or
a regime-specific 2020 artifact (H_WWWWW's own pattern, and the pattern several other Discovery-phase checks
this session also showed).

**A useful clarification of this session's own accumulating picture**: this candidate's own year-robustness
profile was the cleanest found all session (all 4 dev years correctly signed, 2020 the *weakest* not the
strongest) — precisely the opposite of the "2020-dominated" red flag that closed several other candidates.
That a candidate specifically screened for NOT being a 2020 artifact still failed to reach significance on
full-power validation data suggests the underlying continuation lean, if real at all, may simply be too small
in magnitude for this project's own materiality/significance standards at a single-day horizon — not that the
year-robustness screening itself is unreliable (it correctly avoided a spurious, single-year-driven pattern
here too).

**Per RESEARCH_RULES.md 0.7/0.21, not chased further in this same round** — no reweighting of the gap vs. opening-move
components, no alternative combination formula, and no different horizon is tested here. A genuinely fresh,
independently-motivated future attempt (e.g., a longer forward horizon, or weighting the two components
differently based on some independently-justified rationale) would be a legitimate, distinct future candidate,
not pursued in this trial.

## 4. Variant budget

1 trial logged (`H_YYYYY_total_early_move_continuation_mnq`, phase 5,
`dev_2020_2023_then_validation_2024`). **Cumulative count: 154/155 — 1 remaining, the final trial under the
current ceiling.**
