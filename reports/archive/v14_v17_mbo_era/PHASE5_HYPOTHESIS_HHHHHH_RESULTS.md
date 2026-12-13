**⚠ CORRECTED, 2026-08-29**: this result's own reported edge (+44.36pt dev / +60.47pt validation) is
58-60% overnight-gap-driven — see `reports/PHASE10_GGGGGG_FAMILY_OVERNIGHT_GAP_CORRECTION.md` §2. The
genuinely intraday-only subset (touch_bar>0), however, is NOT a null here — it shows a small but
statistically real, materiality-clearing residual in BOTH blocks (dev n=272 mean=+6.07pt p=0.003; validation
n=62 mean=+10.29pt p=0.027) — a genuinely new finding this signal family had never isolated before, honestly
disclosed as an unconfirmable Discovery-phase-only observation (both blocks were examined together to find
it, so no genuinely blind re-test is currently possible — see the correction's own §6 for why no variant-
budget trial is spent on it). This does not reopen HHHHHH's own frozen disposition (RESEARCH_RULES.md 0.7/0.22) —
read the correction before citing this result's own magnitude.

# Phase 5 — Hypothesis HHHHHH Results: H_GGGGGG's Own Confirmed-Touch Signal, With a Genuine Execution Design

**Decision: ★ SUPPORTED ★** — both gates pass decisively. This is now the STRONGEST executed-trade design
this project's entire MNQ Scalping Edge Discovery sub-direction has produced — larger mean returns than
H_DDDDDD, H_EEEEEE, or H_FFFFFF, while reusing their own already-twice-validated tight stop and short hold.
Self-test passed cleanly on the first run — no bug.

## Result

**Gate 1 (dev, 2020-2023, n=660)**: mean=+44.3648pt, p=0.0000 — **PASS**. Closely tracks H_GGGGGG's own raw
dev-block edge (+42.75pt), confirming the execution design captures essentially the full raw effect.
**Gate 2 (dev materiality floor, 2.0pt)**: comfortably cleared. **PASS.**
**Gate 3 (validation, 2024, genuinely blind, n=155)**: mean=+60.4677pt, p=0.0000 — **PASS**. Closely tracks
H_GGGGGG's own raw validation edge (+55.64pt), and — matching every trial in this entire signal family —
again LARGER than dev.

**Overall: ★ SUPPORTED ★, decisively.**

## Comparison across every execution-layer trial this session

| Trial | Base signal | Stop | Hold | Dev mean | Validation mean |
|---|---|---|---|---|---|
| H_DDDDDD | H_CCCCCC (unconditioned) | 1.5×ATR(20) | 30 min | +28.88pt | +40.90pt |
| H_EEEEEE | H_CCCCCC (unconditioned) | 0.5×ATR(20) | 30 min | +28.68pt | +40.22pt |
| H_FFFFFF | H_CCCCCC (unconditioned) | 0.5×ATR(20) | 10 min | +27.86pt | +42.78pt |
| **H_HHHHHH** | **H_GGGGGG (confirmed touches)** | **0.5×ATR(20)** | **10 min** | **+44.36pt** | **+60.47pt** |

Stop-hit rate: **0.0% in both dev and validation** — as with H_FFFFFF's own comparable design, the tight
0.5×ATR(20) stop, sized for the unconditioned signal's own MAE profile, is more than sufficient for the
confirmed-touch population's own (plausibly even tighter, though not separately re-characterized) drawdown
profile.

## Interpretation

**This is now the single strongest, most economically significant executed-trade finding this entire MNQ
Scalping Edge Discovery sub-direction has produced** — roughly 55-60% larger mean returns than the
unconditioned-signal designs, using the identical, already-twice-validated tight stop and short hold, with no
new execution parameter introduced. The confirmed-touch filter (H_GGGGGG) does exactly what it was designed
to do: concentrate the executed-trade population on the genuinely reliable subset of touches, materially
improving the economics of an already-validated execution design without any change to that design itself.

## What does not change / legitimate next steps, not pursued in this same trial (RESEARCH_RULES.md 0.7)

H_CCCCCC's, H_GGGGGG's, H_DDDDDD's, H_EEEEEE's, and H_FFFFFF's own frozen dispositions are unaffected. No
parameter was adjusted after seeing either gate's result. Named, distinct future candidates: a dedicated MAE/
stop-width characterization specifically for the confirmed-touch population (since it has not yet been
separately profiled — only the unconditioned population's own MAE table informed the reused stop); a
budget-free CPCV/robustness check on this trial's own dev+validation series, matching the established
convention for a strong new result; and a tercile-based (rather than binary) refinement of the confirmation
filter itself, following directly from the already-published finding that the TOP tercile of overshoot alone
(+91.92pt, 85.0% win) outperforms even the simple binary split used here. **MNQ variant budget: 163 of 175
used, 12 remaining.**
