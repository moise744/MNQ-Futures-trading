# MNQ Phase 5 — Hypothesis QQQ Results: NOT SUPPORTED — Wrong-Signed, Clean Null

**Result: NOT SUPPORTED — a clean falsification on the dev block, not a near-miss.** The predicted yen
carry-unwind contagion effect is not present; if anything the relationship within the extreme subset runs
opposite to the predicted direction. Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_QQQ_PREREGISTRATION.md`. Script: `scripts/phase5_hypothesis_qqq_jpy_carry_unwind.py`.

## 1. Result

Dev block (2020-2023), frozen bottom-quartile jpy_change threshold (≤−0.2800, sharp yen strengthening):

| Metric | Value |
|---|---|
| Qualifying days (pooled count) | 256 |
| Gate 1 correlation (predicted POSITIVE) | r=−0.1239, p=0.2010 |
| Sequential (non-overlapping) trades | 196 |
| Gate 2 (sequential) mean edge | −1.4133 pts, p=0.9560, short of the 2.0pt floor |

**Gate 1 (dev correlation, predicted POSITIVE): FAIL — wrong sign, not a power issue.** Within the already-
extreme (sharpest yen-strengthening) subset, more extreme yen strengthening correlates with a *relatively
better*, not worse, next-day MNQ return — the opposite of the predicted contagion direction. **Gate 2 also
fails**: the sequential mean edge is essentially zero (−1.41pt) and nowhere near significant (p=0.956). Per the
pre-registration, the validation block (which includes the August 2024 yen-carry-unwind episode) was correctly
not touched.

## 2. Interpretation

No evidence of a next-day contagion effect from sharp yen strengthening into MNQ, at this specific
construction (bottom-quartile daily JPY change, 1-day-forward, sequential). This is a genuinely different
failure mode from this session's rates-channel family (FFF/GGG/HHH/OOO/PPP, all correctly-signed-but-
underpowered) — here the raw relationship itself runs the wrong direction, not merely underpowered. A plausible
(not proven) explanation: the yen-carry-unwind mechanism may be real but concentrated in specific, rare,
large-scale episodes (like August 2024) rather than showing up as a general property of the bottom quartile of
ordinary daily JPY moves — a threshold or magnitude-specific construction this test's own frozen quartile-based
design was not built to isolate, and is not re-tested here after seeing the result (RESEARCH_RULES.md 0.7).

## 3. Disposition

Closed, NOT SUPPORTED per its own frozen rule. Not chased with a different threshold, horizon, or magnitude
definition. This closes out the last of this session's genuinely distinct fresh mechanism attempts within the
FX/cross-asset space.

## 4. Variant budget

MNQ trial, spending 1 of 2 remaining. **MNQ track: 94 of 95 used, 1 remaining.**
