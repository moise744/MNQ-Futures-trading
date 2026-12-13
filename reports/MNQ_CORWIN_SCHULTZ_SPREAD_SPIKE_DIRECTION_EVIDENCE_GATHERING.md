# MNQ Corwin-Schultz Spread Spike Direction — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.303+)
**Status:** Track B, OHLC-native microstructure search. Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

Closes out the OHLC-only spread-estimator family symmetrically: the Corwin-Schultz (2012) high-low spread estimator (already validated as a magnitude classifier, v22.294-295, and tested once as a LEVEL-regime direction predictor, v22.297, NULL) retested here as a SPIKE/change-point event — the same treatment already applied to Roll's own estimator (v22.302, MARGINAL spike / v22.303, NULL compression).

**Mechanism, both tested equally**: CONTINUATION vs. REVERSION, identical to the Roll-spread spike account.

## 2. Construction

`scripts/mnq_corwin_schultz_spread_spike_direction_evidence_gathering.py`. Reuses `compute_cs_spread()` from v22.294 verbatim. Causal z-score computed on the compact non-NaN cs_spread series before reindexing back (the same bug-fixed convention as v22.302, applied proactively here since `compute_cs_spread` has an even larger per-day NaN gap than Roll's own series). Top-decile z-score = spike event; direction = sign(close − open); forward return signed onto that direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 29,209 | +0.000000 | 0.9720 (ns, continuation) |
| Development | 10m | 29,208 | −0.000004 | 0.7633 (ns, reversion) |
| Development | 15m | 29,208 | −0.000012 | 0.4820 (ns, reversion) |
| Validation | 5m | 29,195 | −0.000001 | 0.9520 (ns, reversion) |
| Validation | 10m | 29,194 | −0.000000 | 0.9633 (ns, reversion) |
| Validation | 15m | 29,194 | +0.000003 | 0.8733 (ns, continuation) |

No cell approaches significance anywhere on a very large, well-powered sample (n≈29,200/block); the sign is inconsistent both within and between blocks.

## 4. Classification

**NULL** — a decisively negative result, cleaner than the mildly sign-consistent (but non-significant) LEVEL-regime companion (v22.297). Closes out both the Roll and Corwin-Schultz OHLC-only spread estimators, at both tails (spike and compression, MNQ side), as directional predictors — the "coiled spring" account these estimators support (v22.290/294) remains a genuine, decisive Question A (magnitude) finding, with no Question B (direction) analogue found in any of the four variants tested.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used).
