# XAU/USD Sweep-Failure-Reclaim: Spread-Level Conditioning — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.195)
**Status:** Budget-free Discovery-phase screen. Not a pre-registered hypothesis. XAU/USD-OHLC ledger unaffected (1/60 used).

## 1. Motivation

Extending the spread-conditioning idea (v22.192-193, MARGINAL wide-spread lead on the prior-day breakout) to the other already-tested prior-day-level mechanism on this track: liquidity sweep-failure-reclaim (v22.53, NULL). A structurally distinct event type (a fade at the level, not a genuine break through it) — tests whether the same conditioning dimension discriminates a different mechanism, not merely a second cut of the same one.

**Mechanism, named loser, both tested equally**: WIDE-SPREAD/GENUINE-REJECTION (elevated spread reflects genuine dealer uncertainty resolving decisively, strengthening the fade signal) vs. NARROW-SPREAD/ORDINARY-FADE (a calm, low-stress reclaim could be the more reliable signal).

## 2. Construction

`scripts/xauusd_sweep_reclaim_spread_conditioning_evidence_gathering.py`. Reuses the identical sweep-failure-reclaim event definition from v22.53 verbatim and the causal spread z-score from v22.156 verbatim. Events split into within-block spread-z terciles at the reclaim bar itself.

## 3. Result

| Block | Group | n | 5m | 10m | 15m |
|---|---|---|---|---|---|
| Development | Wide spread | 131 | +0.000027 (p=0.809) | +0.000083 (p=0.161) | −0.000035 (p=0.881) |
| Development | Narrow spread | 131 | +0.000097 (p=0.057) | +0.000112 (p=0.239) | +0.000289 (p=0.0053, SIG) |
| Validation | Wide spread | 131 | −0.000060 (p=0.094) | −0.000057 (p=0.850) | −0.000167 (p=0.0387, SIG) |
| Validation | Narrow spread | 131 | +0.000016 (p=0.758) | −0.000006 (p=0.946) | +0.000118 (p=0.169) |

No coherent pattern: development's own significant cell is narrow-spread/continuation; validation's own significant cell is wide-spread/reversal — opposite groups significant in opposite directions across blocks, with no cross-block or cross-group consistency.

## 4. Classification

**NULL for the discrimination hypothesis.** Unlike the prior-day breakout's own wide-spread subgroup (v22.192-193, MARGINAL, sign-consistent across all 6 pooled cells), spread level does not discriminate this structurally different sweep-failure-reclaim mechanism in any coherent way. Does not alter v22.53's own pooled NULL classification. Informative scope-bounding: spread conditioning's own partial success on the breakout construction does not generalize to every prior-day-level mechanism on this track.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
