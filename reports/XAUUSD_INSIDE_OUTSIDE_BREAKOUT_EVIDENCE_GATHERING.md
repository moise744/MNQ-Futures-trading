# XAU/USD Inside-Outside (Contraction-then-Expansion) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.351+)
**Status:** Cross-instrument replication of the MNQ Inside-Outside candidate (v22.351, MARGINAL). Budget-free Discovery-phase, no variant budget consumed. **NULL — does not replicate MNQ's own reversal-favoring finding.**

## 1. Motivation

Tests whether the "Inside-Outside" (ioi) 3-bar contraction-then-expansion sequence — just tested on MNQ (v22.351, MARGINAL, decisively favoring REVERSAL in development) — shows the same shape on XAU/USD. Built and parameterized independently per Part I §2/§22's own cross-asset-independence requirement, no assumption the MNQ result transfers.

## 2. Construction

`scripts/xauusd_inside_outside_breakout_evidence_gathering.py`. NY-session-only 1-minute bars; identical contraction/expansion logic to the MNQ screen — bar 2 fully inside bar 1's own range, bar 3 fully outside bar 2's own range; direction = sign(close3 − open3); fires at bar 3's own close.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=8,976) | ns at all 3, negligible magnitude (\|mean\|≤0.000011) | mirror image |
| Validation (n=8,622) | ns at all 3, negligible magnitude (\|mean\|≤0.000009) | mirror image |

No cell approaches significance in either block. MNQ's own decisive development-block reversal effect (all 3 horizons significant) does not appear at all on XAU/USD.

## 4. Classification

**NULL — does not replicate.** MNQ's own reversal-favoring finding for the identical construction (v22.351, MARGINAL) does not transfer to XAU/USD, a genuinely informative negative result about the scope of the mechanism. Does not alter MNQ's own v22.351 classification, which stands entirely on its own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
