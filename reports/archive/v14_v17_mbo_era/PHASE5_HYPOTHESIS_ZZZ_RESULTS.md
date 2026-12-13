# MNQ Phase 5 — Hypothesis ZZZ Results: NOT SUPPORTED — Correctly Signed But Weak, a Genuine Null

**Result: NOT SUPPORTED — correctly signed (positive, as predicted) but weak and not statistically
distinguishable from zero.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_ZZZ_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_zzz_1min_strong_body_continuation.py`.

## 1. Result

Dev block (2020-2023), full 4-year RTH sample (binary signal, no threshold to freeze):

| Metric | Value |
|---|---|
| Qualifying (sequential, non-overlapping) trades | 20,310 |
| Gate (mean, predicted POSITIVE) | **mean=+0.0658 pts, p=0.6550** |
| Stop-hit rate | 56.8% |
| Up/down split | 10,586 up, 9,724 down (balanced) |

**Gate 1: FAILS** — the mean is correctly signed (positive, matching the predicted continuation direction) but
tiny and not remotely significant (p=0.655) at a very large sample (n=20,310). **Gate 2: FAILS** — far short of
the 0.5pt materiality floor. Per the pre-registration, both dev gates are required; the validation block was
correctly not touched.

## 2. Interpretation

**This is a genuine, uninformative-in-the-predicted-direction null — a materially different outcome from
VVV and YYY**, both of which were decisively wrong-signed at high significance. Here, the point estimate leans
in the *correct* direction but the effect is statistically indistinguishable from noise at a sample size large
enough to detect even a small real effect had one existed (compare WWW's own p=0.0010 at a comparable n=14,149).
This is informative in its own right: ZZZ selects the **structural complement** of YYY's own bar population
(minimal-wick, dominant-body "marubozu-style" bars vs. YYY's dominant-wick "rejection" bars) — the two trials
together suggest that a bar's own wick/body geometry alone, in either direction (strong rejection or strong
conviction), is not a reliable standalone predictor of the next 10 minutes on MNQ's 1-minute bars: YYY's
dominant-wick bars showed a real, significant (wrong-signed) effect, while ZZZ's dominant-body bars showed
essentially none. Whatever signal exists in single-bar geometry appears concentrated specifically in the
wick/rejection dimension, not the body/conviction dimension — a useful negative result for narrowing any future
work in this specific micro-pattern space.

## 3. Disposition

Closed, NOT SUPPORTED. A clean, decisive null in the intended direction — not chased with a different body-
dominance threshold or hold time in the same trial.

## 4. Variant budget

MNQ trial, spending 1 of 3 remaining. **MNQ track: 103 of 105 used, 2 remaining.**
