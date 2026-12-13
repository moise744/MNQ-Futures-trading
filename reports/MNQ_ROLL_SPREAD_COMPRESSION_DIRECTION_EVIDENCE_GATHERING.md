# MNQ Roll-Implied-Spread Compression Direction — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.302+)
**Status:** Track B, OHLC-native microstructure search. Budget-free Discovery-phase screen, no variant budget consumed. **NULL.**

## 1. Motivation

A symmetric, independently-motivated follow-up to v22.302 (Roll-spread SPIKE direction, MARGINAL) — explicitly not a rescue (Part I §12): does the OPPOSITE tail, a sudden COMPRESSION of Roll's implied spread (unusually tight, efficient liquidity), show any directional tendency? Mirrors XAU/USD's own real-spread-compression-direction screen (v22.157, NULL).

**Mechanism, both tested equally**: CONTINUATION (tight liquidity lets a genuine move propagate cleanly) vs. REVERSION (an abnormally calm reading is itself the "compressed coil" preceding a reversion, per the same account tested at the opposite extreme in v22.302).

## 2. Construction

`scripts/mnq_roll_spread_compression_direction_evidence_gathering.py`. Reuses `build_signal()` from v22.302 verbatim (Roll spread, causal z-score against a trailing 500-bar distribution on the compact non-NaN series). Bottom-decile z-score = compression event (mirror image of v22.302's own top-decile spike); direction = sign(close − open); forward return signed onto that direction. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 27,653 | −0.000015 | 0.1340 (ns, reversion) |
| Development | 10m | 27,653 | −0.000004 | 0.8033 (ns, reversion) |
| Development | 15m | 27,653 | −0.000010 | 0.5447 (ns, reversion) |
| Validation | 5m | 27,661 | −0.000001 | 0.9613 (ns, reversion) |
| Validation | 10m | 27,661 | −0.000004 | 0.7280 (ns, reversion) |
| Validation | 15m | 27,661 | −0.000007 | 0.5807 (ns, reversion) |

No cell approaches significance anywhere on a large, well-powered sample (n≈27,650-27,660/block); all 6 cells lean weakly reversion (no sign flip) but every point estimate is negligible.

## 4. Classification

**NULL** — a decisively negative result, cleaner than the spike-direction screen's own MARGINAL shape. Closes out both tails (spike and compression) of Roll's implied spread as change-point directional predictors on MNQ.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used).
