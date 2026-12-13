# XAU/USD V-Shaped Capitulation Reversal — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.356+)
**Status:** Cross-instrument replication of the MNQ V-shaped reversal candidate (v22.356, MARGINAL). Budget-free Discovery-phase, no variant budget consumed. **NULL — does not replicate MNQ's own continuation-favoring finding.**

## 1. Motivation

Tests whether the V-shaped capitulation-reversal construction — just tested on MNQ (v22.356, MARGINAL, decisively favoring CONTINUATION in development) — shows the same shape on XAU/USD. Built and parameterized independently per Part I §2/§22's own cross-asset-independence requirement, no assumption the MNQ result transfers.

## 2. Construction

`scripts/xauusd_v_shaped_reversal_evidence_gathering.py`. NY-session-only 1-minute bars; identical streak/reversal logic to the MNQ screen, own instrument's own trailing-20-day body-size threshold computed fresh.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=578) | ns at all 3, leans REVERSAL (opposite MNQ's own sign) | mirror image |
| Validation (n=521) | ns at all 3, leans CONTINUATION (matches MNQ's own sign), 10m a near-miss (p=0.0547) | mirror image |

The sign flips between blocks, the opposite of MNQ's own within-instrument sign consistency (fade, not flip).

## 4. Classification

**NULL — does not replicate.** MNQ's own decisive development-block continuation effect does not appear on XAU/USD; if anything development leans the opposite direction. Does not alter MNQ's own v22.356 classification, which stands entirely on its own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
