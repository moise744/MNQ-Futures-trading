# Phase 5 — Hypothesis BBBBBB Results: H_XXXXX's Own Signal, With a Genuine Execution Design

**Decision: NOT SUPPORTED** — Gate 1 (dev) fails on statistical significance, not on sign or materiality.
Validation block correctly never touched, per the frozen three-gate rule. Construction frozen in
`reports/PHASE5_HYPOTHESIS_BBBBBB_PREREGISTRATION.md`, unmodified. No construction bug this time — both
self-tests (the streak-panel construction, reused verbatim from H_XXXXX, and the new entry/stop/exit logic)
passed cleanly on the first run.

## Result

**Gate 1 (dev, 2020-2023, n=242)**: mean=+17.2532pt, p=0.1030 — correctly signed, a genuine near-miss, but
**not significant. FAIL.**
**Gate 2 (dev materiality floor, 2.0pt)**: +17.25pt clears it comfortably. **PASS** (reported for
transparency; moot since Gate 1 already failed).
**Gate 3**: correctly never touched, per the pre-registration's own frozen rule.

**Overall: NOT SUPPORTED.**

## The stop-design finding replicates H_AAAAAA's own result

**Stop-hit rate: 1.2%.** Mean stop distance: ≈375pt (1.5×ATR(20)). Exactly as with H_AAAAAA, the wide,
mechanism-derived ATR-scaled stop essentially never binds — a dramatic contrast with the already-
characterized tight-stop scenario for this exact signal (`scripts/characterize_xxxxx_mae_execution.py`
found a 5-25pt fixed stop would trigger on 81-93% of qualifying days, even worse than H_ZZZZZ's own already-
established tight-stop problem, since H_XXXXX's own median MAE is −72.25pt, wider than ZZZZZ's −55.62pt).
**This is now the SECOND consecutive execution-layer trial this session (after H_AAAAAA) where the ATR-scaled
stop worked exactly as designed** — the execution-design principle (replace an untenable tight stop with a
wide, non-fitted, mechanism-derived one) generalizes across both signal families tested so far.

## A genuinely informative pattern across both this session's execution-layer trials

Both H_AAAAAA and H_BBBBBB show the SAME qualitative shape: the underlying raw-correlation test (H_ZZZZZ's
own r=+0.1821/p=0.0000 on its qualifying subset; H_XXXXX's own dev-block near-miss at p=0.0556) looked
stronger, on its own terms, than the corresponding EXECUTED-TRADE version of the same signal once entry/stop/
exit are actually applied (AAAAAA's dev p=0.0000 held up; BBBBBB's dev weakened to p=0.103). This is plausibly
explained, not established, by the difference between a raw predictor-outcome correlation (which uses the
full continuous `rest_move`/`aligned_move` variable) and an executed trade's own point return (which is
truncated at the stop level on the rare days it binds, and otherwise equals the same close-to-close move) —
the truncation itself should, if anything, reduce variance and help significance, so the more likely
explanation is simply that BBBBBB's own dev-block sample (n=242) is smaller than the full streak-qualifying
population XXXXX's own raw test used, since a small number of qualifying days lack a valid ATR(20) value
(the 20-day warmup at the start of the sample) or a valid RTH window. Not chased further this round
(RESEARCH_RULES.md 0.7/0.21) — disclosed as an honest, unresolved observation for a future session, not converted
into a same-round threshold or construction change.

## What does not change

H_XXXXX's, H_AAAAAA's, H_ZZZZZ's, H_UUUUU's, and H_YYYYY's own frozen dispositions are unaffected (RESEARCH_RULES.md
0.7/0.22 — this is a new, distinct execution-layer hypothesis on an already-independent signal, not a
re-test of any of them). No threshold, stop multiple, or exit rule was adjusted after seeing the dev result.
**MNQ variant budget: 157 of 175 used, 18 remaining.**
