# MNQ Nested Triple-Inside-Bar Breakout — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.340+)
**Status:** Track B, a fifth fresh BASE mechanism this session — a deeper 3-bar nested compression than the already-tested single inside bar. Budget-free Discovery-phase, no variant budget consumed. **NULL, with a disclosed power caveat.**

## 1. Motivation

Tests a "triple nested inside bar" — 3 consecutive 1-minute bars, each fully contained within the immediately preceding bar's own high-low range — a materially deeper compression than the already-tested single inside bar (v19.24, NULL) and genuinely distinct from NR7 (v22.83/84, NULL, a daily-resolution measure, not a nested-containment one).

**CONTINUATION/COMPRESSION-RELEASE account:** three successive bars of shrinking range reflect a genuine, tightening consolidation building energy for a decisive move once it breaks. **REVERSAL/FALSE-BREAKOUT account:** a nested consolidation this tight signals indecision/thin participation, and the eventual breakout is more likely an initial false move. Both tested equally.

## 2. Construction

`scripts/mnq_nested_inside_bar_breakout_evidence_gathering.py`. RTH-only, pure OHLC. A nested-triple-inside event requires 3 consecutive strict containments (each bar fully inside the preceding one), all within the same trading day. The breakout event fires at the first subsequent bar whose own close moves beyond the innermost bar's own high or low — fully causal.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=56) | ns at all 3 (5m p=0.97, 10m p=0.08 near-miss, 15m p=0.08 near-miss), leans reversal | mirror image |
| Validation (n=61) | ns at all 3 (p=0.33/0.24/0.17), leans continuation (opposite of dev) | mirror image |

No cell approaches significance in either block. Development leans weakly toward reversal (two near-misses); validation leans weakly toward continuation — a genuine sign inconsistency, not a fading real effect.

## 4. Classification

**NULL, with a disclosed power caveat.** The nested-triple-inside condition is genuinely rare (only 56-61 events per block over 3 years, a deep compression is uncommon at 1-minute resolution) — the sign inconsistency between blocks is consistent with noise at this sample size, not a real, replicated effect in either direction.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
