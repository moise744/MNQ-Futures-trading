# Phase 5 — Hypothesis DDDDDD Results: H_CCCCCC's Own Signal, With a Genuine Execution Design

**Decision: ★ SUPPORTED ★** — both gates pass decisively, and (matching H_CCCCCC's own raw-edge pattern
exactly) the validation-block effect is LARGER than dev's own. This is the session's second fully SUPPORTED
formal hypothesis (after H_TTTTT), and the first execution-layer trial this session (after H_AAAAAA and
H_BBBBBB, both NOT SUPPORTED near-misses) to clear every gate outright.

A self-test bug was found and fixed twice before trusting any real result — both in the newly-written test
fixtures themselves, not in `build_trades`'s own logic (RESEARCH_RULES.md 0.7's explicit allowance to fix new,
not-yet-trusted code before touching real data): the first fixture had a short position's own price path
accidentally reach the stop level exactly at the boundary of the test window (an off-by-construction error in
the synthetic price path, not the stop-check logic); the second (overlap-skip) fixture reused a price path
from the first test that caused an early stop-out, defeating the intended test of the overlap-skip branch.
Both were corrected with dedicated, independent synthetic fixtures before the real dev/validation gates were
run.

## Result

**Gate 1 (dev, 2020-2023, n=978)**: mean=+28.8845pt, p=0.0000 — cleanly significant, closely matching
H_CCCCCC's own already-published raw-edge dev result (+27.92pt). **PASS.**
**Gate 2 (dev materiality floor, 2.0pt)**: comfortably cleared. **PASS.**
**Gate 3 (validation, 2024, genuinely blind, n=213)**: mean=+40.9002pt, p=0.0000 — closely matching
H_CCCCCC's own raw-edge validation result (+40.53pt), and again LARGER than dev, not attenuated. **PASS.**

**Overall: ★ SUPPORTED ★.**

## The stop essentially never binds — a genuinely different, more favorable profile than H_AAAAAA/H_BBBBBB

**Stop-hit rate: 0.0% in BOTH dev and validation.** Mean stop distance ≈380-417pt (1.5×ATR(20), reused
unchanged from H_AAAAAA's/H_BBBBBB's own established convention). Unlike those two trials — where the same
wide stop replaced an untenable tight one — here the stop is so comfortably oversized relative to
H_CCCCCC's own already-characterized, much tighter MAE profile (median −14pt at the 30-minute horizon,
`PHASE6_ZZZZZ_EXECUTION_DESIGN_CHARACTERIZATION.md`-style analysis in
`scripts/characterize_cccccc_execution_design.py`) that it was never once triggered across 1,191 combined
trades. This is disclosed honestly, not glossed over: **the ATR-scaled stop, as specified, contributed
nothing to this particular result** — the same net outcome would very likely have been obtained with no stop
at all, or a materially tighter one, over this specific sample. This does not retroactively make the stop a
poor design choice (it was chosen for consistency and to avoid overfitting to this hypothesis's own MAE
table, per RESEARCH_RULES.md 0.7, exactly as intended) — it simply means this specific trial's own SUPPORTED result is
not informative about how a genuinely tight, scalp-appropriate stop would perform. A dedicated, freshly
pre-registered tight-stop variant is named as a legitimate, distinct future trial to test that question
directly, not performed here.

## Interpretation

**This closes the loop from raw edge (H_CCCCCC) to a fully executed, cost-comfortable, 30-minute-hold trade
design, with both gates passing decisively and the validation block replicating (indeed strengthening) the
dev-block result.** Combined with the already-established characterization (the effect materializes almost
entirely within the first 5-30 minutes, unlike every other candidate this session), this is the strongest
overall MNQ finding produced by this entire scalping-discovery sub-direction to date. It remains, honestly, a
30-minute HOLD, not yet a true "in-and-out" scalp in the sense of a few minutes — but it is a materially
better match to RESEARCH_RULES.md §0.25's own scalping-execution mandate than any prior candidate this session,
whose own edges required multi-hour or full-session holds to realize.

## What does not change / legitimate next steps, not pursued in this same trial (RESEARCH_RULES.md 0.7)

H_CCCCCC's, H_AAAAAA's, H_BBBBBB's, and every other prior hypothesis's own frozen dispositions are unaffected.
No threshold, stop multiple, or exit rule was adjusted after seeing either gate's result. Named, distinct
future candidates: a genuinely tighter, freshly pre-registered stop variant (to test whether a scalp-
appropriate stop distance, not merely a consistency-preserving wide one, still clears both gates); a shorter
hold-time variant (since the characterization showed most of the edge is captured by +5-10 minutes already);
and a magnitude-conditioned refinement (does the size of the touch-day's own overshoot past the level predict
a stronger or weaker continuation, mirroring the already-established magnitude-tercile logic used for
H_ZZZZZ). **MNQ variant budget: 159 of 175 used, 16 remaining.**
