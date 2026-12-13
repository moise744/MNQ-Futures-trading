# XAU/USD Prior-Close-vs-VWAP → Next-Day Return — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.358+)
**Status:** Cross-instrument replication of the MNQ prior-close-vs-VWAP candidate (v22.358, MARGINAL for REVERSION). Budget-free Discovery-phase, no variant budget consumed. **NULL — does not replicate; a genuine sign inconsistency both against MNQ's own finding and within XAU/USD's own two blocks.**

## 1. Motivation

Tests whether the prior-close-vs-VWAP construction — just tested on MNQ (v22.358, MARGINAL for REVERSION) — shows the same shape on XAU/USD. Built and parameterized independently per Part I §2/§22's own cross-asset-independence requirement, no assumption the MNQ result transfers. Labeled `OHLC+volume(broker-specific)` per Part I §3.

## 2. Construction

`scripts/xauusd_prior_close_vs_vwap_next_day_evidence_gathering.py`. NY-session-only 1-minute bars; causal within-day cumulative VWAP with a zero-volume-day guard (the same Sunday-stub/thin-quote fix already established, v20.15/v22.104/v22.114/v22.215); prior_close_vs_vwap = sign(prior day's own final NY-session close − prior day's own final VWAP); forward return = today's own full NY-session return.

## 3. Result

| Block | CONTINUATION | REVERSION |
|---|---|---|
| Dev (n=774) | **SIG POSITIVE** (p=0.0373) | mirror image, SIG NEGATIVE |
| Validation (n=774) | ns, weakly negative (reversion-leaning) | mirror image |

Development is significant for CONTINUATION — the OPPOSITE direction from MNQ's own decisive development-block REVERSION finding. Validation is not significant and leans the opposite way from development (reversion-leaning) — a genuine sign flip within XAU/USD's own two blocks, not merely a fade.

## 4. Classification

**NULL — does not replicate.** MNQ's own reversion-favoring development effect appears with the opposite sign on XAU/USD, and XAU/USD's own two blocks disagree with each other in sign — a doubly-inconsistent result, reading as noise rather than a genuine, transferable effect. Does not alter MNQ's own v22.358 classification, which stands entirely on its own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
