# MNQ Close-vs-VWAP 2-Day Streak — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.361+)
**Status:** Track B, a nineteenth fresh BASE mechanism this segment. Budget-free Discovery-phase, no variant budget consumed. **MARGINAL for REVERSION — consistent with, but not sharpening, the single-day finding.**

## 1. Motivation

Tests a 2-DAY STREAK of the same close-vs-VWAP sign (already tested as a single-day signal, v22.358, MARGINAL for REVERSION) — does requiring the same sign on both of the two immediately preceding days sharpen the already-documented single-day effect? Independently motivated (a persistent 2-day imbalance should reflect a more established regime than a single day), not a rescue of v22.358's own already-classified result — the single-day finding stands unchanged regardless of this screen's own outcome.

**CONTINUATION account:** a persistent 2-day imbalance reflects genuine, still-unresolved pressure, more likely to carry forward. **REVERSION account:** 2 consecutive days closing away from their own VWAP represents an even larger accumulated premium/discount, more likely to mean-revert. Both tested equally.

## 2. Construction

`scripts/mnq_close_vs_vwap_streak_evidence_gathering.py`. Reuses the identical causal VWAP computation from v22.358 verbatim. Streak = the two immediately preceding trading days both showing the same close-vs-VWAP sign; forward return = today's own full RTH-session return.

## 3. Result

| Block | CONTINUATION | REVERSION |
|---|---|---|
| Dev (n=375) | **SIG NEGATIVE** (p=0.0333) | mirror image, SIG POSITIVE |
| Validation (n=390) | ns, same (reversion-favoring) sign | mirror image |

Development decisively favors REVERSION (weaker p-value than the single-day version's own p=0.0107, on roughly half the sample — the streak requirement did not sharpen the effect). Validation fades to non-significance but stays correctly signed.

## 4. Classification

**MARGINAL for REVERSION** — consistent in direction and shape with the single-day finding (v22.358), but the 2-day persistence requirement does not sharpen it, only reduces the sample size. Does not alter v22.358's own classification, which stands on its own evidence.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
