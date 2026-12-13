# MNQ Inside-Outside (Contraction-then-Expansion) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.350+)
**Status:** Track B, a thirteenth fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **MARGINAL for REVERSAL.**

## 1. Motivation

Tests the "Inside-Outside" (ioi) 3-bar sequence — a contraction bar (bar 2 fully contained within bar 1's own range) immediately followed by an expansion bar (bar 3's own range fully contains bar 2's own range). Genuinely distinct from the already-tested single inside bar (v19.24, NULL), single outside bar (v22.27, NULL), triple nested inside bar (v22.341, NULL, three consecutive contractions, no expansion stage), and range-expansion streak (v22.266, NULL, a run of monotonically increasing ranges irrespective of any prior containment structure) — none of which require this specific two-stage contraction-then-expansion shape.

**CONTINUATION/BREAKOUT account:** the contraction reflects a genuine pause while resting liquidity rebuilds, and the expansion reflects that liquidity being consumed decisively, likely to continue. **REVERSAL/TRAP account:** the sudden expansion overshoots on thin liquidity, mean-reverting once two-sided interest reasserts. Both tested equally.

## 2. Construction

`scripts/mnq_inside_outside_breakout_evidence_gathering.py`. RTH-only, pure OHLC. Contraction: bar 2 fully inside bar 1's own range. Expansion: bar 3 fully outside bar 2's own range. Direction = sign(close3 − open3). Fires at bar 3's own close — fully causal.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=5,436) | **SIG NEGATIVE at all 3 horizons** (5m p=0.0167, 10m p=0.0140, 15m p=0.0147) | mirror image, SIG POSITIVE |
| Validation (n=5,418) | ns at all 3, same (reversal-favoring) sign throughout | mirror image |

Development decisively favors REVERSAL, not the breakout-continuation account, at all 3 horizons. Validation stays correctly signed at every horizon (a fade, not a flip) but never approaches significance.

## 4. Classification

**MARGINAL for the REVERSAL/TRAP account** — a real, decisive development-block effect that does not survive validation, the program's own well-established "real dev effect, fades in validation" shape. Genuinely informative that the classical continuation/breakout account for this sequence is actively contradicted in development.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
