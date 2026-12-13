# MNQ Roll-Implied-Spread Spike Direction — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.301+)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **MARGINAL.**

## 1. Motivation

A genuinely fresh combination: Roll's (1984) implied bid-ask spread — already validated twice as a magnitude/volatility classifier on MNQ and XAU/USD (v22.290-291) and tested once as a LEVEL-regime direction predictor (v22.292, NULL) — used here as a SPIKE/change-point event, mirroring XAU/USD's own real-bid/ask-spread-spike-direction construction (v22.156). MNQ has no real spread data, so Roll's OHLC-only implied estimator is the natural, purely-price-derived analogue. Genuinely distinct from v22.292: a SPIKE is a sudden jump relative to the estimator's own recent trailing behavior (a change-point), not merely "the level happens to be high right now" (a static regime).

**Mechanism, both tested equally**: CONTINUATION (the spike bar's own price action reflects a genuine, still-unfolding directional shock) vs. REVERSION (the spike is transient microstructure noise/bid-ask bounce, correcting once normal conditions return).

## 2. Construction

`scripts/mnq_roll_spread_spike_direction_evidence_gathering.py`. RTH-only, pure OHLC. Roll spread reused verbatim from v22.290 (trailing 20-bar rolling covariance of consecutive price changes, causal, per-day). Causal z-score of the roll_spread series itself against a trailing 500-bar distribution; top-decile z-score = spike event; direction = sign(close − open) of the spike bar. Forward return signed onto that direction. Standard dev 2020-2022/validation 2023-2025 split.

**Bug caught and fixed before trusting any result**: the first run produced 0 events in both blocks. Diagnosis: `roll_spread` has ~20 NaN bars/day (each day's own 20-bar warm-up); a raw `rolling(500, min_periods=500)` window over the full RTH index almost always straddles at least one such daily gap, so `min_periods` is essentially never satisfied and the z-score comes out NaN nearly everywhere. Fixed by computing the rolling z-score on the compact non-NaN `roll_spread` series, then reindexing back to the full index — purely causal, the same convention already used elsewhere in this program for gapped series (v22.114/245).

## 3. Result (post-fix)

| Block | Horizon | n | mean_signed_ret | p |
|---|---|---|---|---|
| Development | 5m | 27,793 | −0.000002 | 0.8793 (ns, reversion) |
| Development | 10m | 27,793 | −0.000002 | 0.8940 (ns, reversion) |
| Development | 15m | 27,793 | −0.000011 | 0.5713 (ns, reversion) |
| Validation | 5m | 27,821 | −0.000014 | 0.1400 (ns, reversion) |
| Validation | 10m | 27,821 | −0.000031 | **0.0180 (SIGNIFICANT, reversion)** |
| Validation | 15m | 27,821 | −0.000035 | **0.0193 (SIGNIFICANT, reversion)** |

This hits the dev-insignificant/validation-significant same-sign asymmetry Part I §10 flags as suspicious — escalated immediately to a year-by-year check before any conclusion was drawn.

## 4. Year-by-year replication (15m horizon)

`scripts/mnq_roll_spread_spike_replication_by_year.py`.

| Year | n | mean | p | Lean |
|---|---|---|---|---|
| 2020 | 9,187 | −0.000017 | 0.6420 | reversion |
| 2021 | 9,278 | +0.000016 | 0.4993 | **continuation (dissent)** |
| 2022 | 9,330 | −0.000025 | 0.4493 | reversion |
| 2023 | 9,234 | −0.000001 | 0.9120 | reversion (~zero) |
| 2024 | 9,308 | −0.000054 | **0.0447 (SIGNIFICANT)** | reversion |
| 2025 | 9,272 | −0.000049 | 0.0920 | reversion (near-miss) |

5 of 6 years lean reversion (only 2021 dissents, weakly); only 2024 is individually significant, and 2023 is essentially exactly zero — the pooled validation-block "significance" traces substantially to 2024 alone, the classic single-year-concentration pattern this program has repeatedly calibrated against (v19.30's own placebo diagnostic: ~26.5% chance of at least one nominally-significant year purely by chance across six independent yearly tests).

## 5. Classification

**MARGINAL** — real, majority-sign-consistent (5/6 years) evidence, insufficient for SUPPORTED or PROMISING/EXPLORATORY once checked against the finer split; the pooled validation significance is not a genuinely reproducible per-year effect. Not escalated further this session (Part I §12, no rescue attempt).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used).
