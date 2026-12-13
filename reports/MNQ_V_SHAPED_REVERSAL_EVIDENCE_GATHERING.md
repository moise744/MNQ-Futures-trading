# MNQ V-Shaped Capitulation Reversal — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.355+)
**Status:** Track B, a sixteenth fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **MARGINAL for CONTINUATION.**

## 1. Motivation

Tests a "V-shaped capitulation reversal" — two consecutive large-bodied bars in the same direction (a streak forming), immediately followed by a large-bodied bar in the OPPOSITE direction whose own body is at least as large as the combined move of the two prior bars. Genuinely distinct from Morning/Evening Star (v22.347, NULL, requires a SMALL middle "indecision" bar), Three White Soldiers/Black Crows (v22.120, MARGINAL, requires 3 same-direction bars, no reversal stage), and momentum ignition (v22.339, NULL, streak + range expansion, no reversal component).

**CONTINUATION account:** the reversal bar reflects a genuine regime change, likely to continue as fresh participants join the new direction. **REVERSAL/EXHAUSTION account:** a violent snap-back this large is itself a capitulation/climax event, and mean-reverts further once absorbed. Both tested equally.

## 2. Construction

`scripts/mnq_v_shaped_reversal_evidence_gathering.py`. RTH-only, pure OHLC. "Large body" = at least 1.5× the same causal trailing-20-day average body-size threshold used for the Morning/Evening Star, Harami, and Belt Hold screens. Streak: two consecutive large-bodied bars, same direction. Reversal bar: a third large-bodied bar, opposite direction, with body ≥ the combined body of the two prior bars. Fires at the reversal bar's own close — fully causal.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=190) | **SIG at 5m/10m** (p=0.0000/0.0207), 15m ns | mirror image |
| Validation (n=171) | ns at all 3, correctly (continuation) signed throughout | mirror image |

Development decisively favors CONTINUATION at the two shorter horizons. Validation stays correctly signed at every horizon (a fade, not a flip) but never approaches significance.

## 4. Classification

**MARGINAL for CONTINUATION** — a real, development-block effect that does not survive validation, the program's own well-established "real dev effect, fades in validation" shape. Genuinely rare event (n≈171-190/block, ~1 event every 4-5 trading days), a real power limitation independent of the sign consistency observed.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
