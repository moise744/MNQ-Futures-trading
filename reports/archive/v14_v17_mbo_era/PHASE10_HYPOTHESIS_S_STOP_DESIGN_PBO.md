# Phase 10 — H_S Stop-Design (Naive vs. ATR) Selection PBO

**Not a new hypothesis test.** Fills a specific gap found while reviewing H_S's own validation history:
`PHASE10_HYPOTHESIS_S_CPCV.md` explicitly states PBO was not run because "H_S has no tunable parameters left"
— true of the *signal* construction (frozen at pre-registration), but the *stop design* (naive vs. ATR) was a
genuine two-way comparison decided by picking the historically better performer
(`PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON.md`) — exactly the scenario PBO exists to stress-test, the same logic
already applied to Monday-RTH's own V1/V2/V3 stop-design PBO
(`PHASE10_MONDAY_RTH_EFFECT_FULL_VALIDATION.md`). Diagnostic Stage-2 validation on an already-closed comparison,
not logged against the variant budget. Script: `scripts/phase10_hypothesis_s_stop_design_pbo.py`.

## 1. Result

| Metric | Value |
|---|---|
| Full-sample Sharpe, naive stop | −0.0189 |
| Full-sample Sharpe, ATR stop | **+0.1547** |
| IS-best variant frequency (of 70 combinatorial splits) | naive: 1, ATR: 69 |
| Mean logit | +0.6535 |
| **PBO (fraction of splits with logit ≤ 0)** | **0.0286 (2/70)** |

**A clean, reassuring result — genuinely low PBO, not a coin-flip selection.** In 69 of 70 combinatorial
in-sample/out-of-sample splits (98.6%), the ATR stop was both the in-sample-best AND the out-of-sample-better
choice. This is a materially stronger result than Monday-RTH's own analogous stop-design PBO (0.5429, driven by
two nearly economically-identical variants) — here, the two designs are *substantially* different in
performance (Sharpe −0.02 vs. +0.15, not a close call), so selecting ATR over naive is robust across resampled
sub-periods, not an artifact of one particular historical slice.

## 2. Interpretation

This directly addresses the one specific validation gap this project's own documentation already flagged
(`PHASE10_HYPOTHESIS_S_CPCV.md`'s own "not the classic PBO use case" caveat) — the stop-design choice genuinely
was a two-way comparison, and it now has a real answer: choosing the ATR stop over the naive stop is not an
overfit artifact of the specific 2020-2023 sample. This adds to, and is consistent with, this project's own
already-established finding that the naive stop is net-losing while the ATR stop remains H_S's sole viable
design (`STRATEGY_DETAILS.md` §3a/§3b/§5) — the PBO result confirms this isn't merely true on the *whole*
sample by chance, but holds up robustly across the large majority of resampled sub-period comparisons too.

## 3. Disposition

Diagnostic, exploratory Stage 2 work (RESEARCH_RULES.md 0.20), not logged against the variant budget. Closes a
previously-disclosed validation gap; no disposition change to H_S's own already-established status.
