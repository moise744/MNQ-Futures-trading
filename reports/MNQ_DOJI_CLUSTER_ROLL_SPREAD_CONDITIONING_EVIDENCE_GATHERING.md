# MNQ Doji-Cluster × Roll-Implied-Spread Conditioning — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.292)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL for the discrimination hypothesis.**

## 1. Motivation

A fresh conditioning of the MNQ Doji-cluster breakout candidate (v22.273/282, MARGINAL) using the newly-validated Roll-implied-spread liquidity classifier (v22.290, PROMISING/EXPLORATORY for magnitude). Not a rescue (Part I §12) — independently motivated: does the already-real continuation effect concentrate in a specific liquidity regime?

**Mechanism, both tested equally**: LOW-liquidity/HIGH-Roll-spread ("genuine imbalance, thin liquidity" — a real directional resolution should carry more in a thinner market) vs. HIGH-liquidity/LOW-Roll-spread ("efficient, well-supported move" — a resolution in a deep, liquid market is more likely genuine and persistent).

## 2. Construction

`scripts/mnq_doji_cluster_roll_spread_conditioning_evidence_gathering.py`. Reuses the Doji-cluster breakout events (v22.273) and the Roll-implied-spread classifier (v22.290) verbatim; events split by within-block Roll-spread tercile at the breakout bar's own timestamp. 15-minute horizon.

## 3. Result

| Block | Subset | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | LOW-liquidity (HIGH spread) | 276 | +0.000279 | 0.2367 (ns, continuation) |
| Development | HIGH-liquidity (LOW spread) | 393 | +0.000097 | 0.2920 (ns, continuation) |
| Validation | LOW-liquidity (HIGH spread) | 258 | +0.000235 | 0.0713 (ns, continuation) |
| Validation | HIGH-liquidity (LOW spread) | 311 | +0.000387 | **0.0240 (SIG, continuation)** |

All 4 cells lean CONTINUATION (matching the base candidate's own direction, no sign flip anywhere). Neither prediction is cleanly confirmed: it is the HIGH-liquidity (LOW-spread) subset, not the predicted LOW-liquidity subset, that clears significance in validation — the opposite ordering from the pre-registered mechanism, though the LOW-liquidity subset's own validation cell is a near-miss (p=0.0713). No clean liquidity-regime separation emerges; the result reads as a general reproduction of the base effect rather than genuine discrimination.

## 4. Classification

**NULL for the discrimination hypothesis** — Roll-implied-spread liquidity regime does not cleanly separate a stronger or weaker Doji-cluster continuation effect. Does not alter v22.273/282's own pooled MARGINAL classification, which stands unchanged.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
