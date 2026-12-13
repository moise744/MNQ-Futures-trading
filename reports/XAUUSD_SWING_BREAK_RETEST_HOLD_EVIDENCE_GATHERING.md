# XAU/USD Swing-Structure Break — Retest-and-Hold — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.344+)
**Status:** Cross-instrument replication of the MNQ swing-break retest-hold candidate (v22.337, MARGINAL). Budget-free Discovery-phase, no variant budget consumed. **NULL — does not replicate MNQ's own reversal-favoring finding.**

## 1. Motivation

Tests whether the classic "break, retest, continue" pattern — just tested on MNQ (v22.337, MARGINAL, decisively contradicting the classic continuation account in favor of REVERSAL at all 3 horizons) — shows the same shape on XAU/USD. Built and parameterized independently per Part I §2/§22's own cross-asset-independence requirement, no assumption the MNQ result transfers.

## 2. Construction

`scripts/xauusd_swing_break_retest_hold_evidence_gathering.py`. NY-session-only 1-minute bars; reuses the generic `detect_swings` fractal-confirmation logic (K=3) verbatim; a single-level swing-structure-break signal built fresh (tracking the most recently confirmed swing high/low); a retest-hold event fires the first bar within a 10-bar window whose own low/high comes within tolerance of the broken level without closing back through it — identical logic to the MNQ screen.

## 3. Result

| Block | CONTINUATION | REVERSAL |
|---|---|---|
| Dev (n=12,812) | ns 10m/15m (p=0.06/0.07), **SIG NEGATIVE 5m (p=0.0027)** | mirror image, **SIG POSITIVE 5m** |
| Validation (n=12,639) | ns 5m/15m, **SIG POSITIVE 10m (p=0.0353)** | mirror image, **SIG NEGATIVE 10m** |

Development's own significant cell (5m) favors REVERSAL, matching MNQ's own direction — but validation's own significant cell (10m) favors CONTINUATION, the opposite direction. This is not a same-horizon match (unlike the swing-break/Roll-spread screen, v22.332, which found a genuine same-horizon cross-block match) — the two blocks disagree both in which horizon is significant and in which direction wins.

## 4. Classification

**NULL — does not replicate MNQ's own reversal-favoring finding.** A genuine cross-instrument, cross-horizon inconsistency: MNQ's own decisive REVERSAL result (all 3 horizons, p≤0.002) does not transfer to XAU/USD, where the direction of the one significant cell per block actually flips between blocks. Does not alter MNQ's own v22.337 classification (MARGINAL for REVERSAL), which stands entirely on its own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (XAU/USD-OHLC ledger, 1/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
