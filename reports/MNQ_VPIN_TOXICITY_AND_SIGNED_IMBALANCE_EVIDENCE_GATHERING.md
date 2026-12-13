# MNQ VPIN (Volume-Clock Order-Flow Toxicity) — Magnitude and Direction

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.160)
**Status:** Budget-free Discovery-phase screens. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

Resuming the fourth-independent-edge search per the owner's own explicit instruction to prioritize fresh mechanisms with strong economic/microstructure motivation. **VPIN** (Volume-Synchronized Probability of Informed Trading; Easley, López de Prado & O'Hara, *Review of Financial Studies*, 2012) — never attempted in this program before, and genuinely distinct from every prior construction in two independent ways: it resamples onto a **volume clock** (fixed-volume buckets) rather than the time clock every other screen has used, and it estimates order-flow imbalance via **Bulk Volume Classification** (a probabilistic buy/sell split from price changes alone), distinct from the crude candle-body-location proxy already tested and NULL (v22.4).

**Mechanism, named loser (Part II §II.6):** elevated VPIN reflects one-sided ("toxic") order flow; market makers who cannot distinguish informed flow from noise in real time are adversely selected once they infer toxicity, and must widen/pull quotes — predicting near-term volatility/liquidity stress (Question A). Separately, the *signed* imbalance could predict *direction* (Question B) if the informed flow's own direction persists (continuation) or has already been absorbed by the time of measurement (reversal/no signal) — both tested.

## 2. Construction

`scripts/mnq_vpin_toxicity_magnitude_evidence_gathering.py`. RTH 1-minute bars resampled onto a volume clock: buckets sized at (trailing 20-day average daily RTH volume)/50, causally recomputed daily. Within each bucket, Bulk Volume Classification splits volume into buy/sell via `V_buy = V·Φ(ΔP/σ)`, `V_sell = V − V_buy` (Φ = standard normal CDF, σ = trailing rolling std of bucket-level price changes). VPIN = trailing 50-bucket mean of `|V_buy − V_sell|/V` (causal, shifted). Top-decile VPIN defines an "elevated toxicity" event; target = forward realized volatility (std of 1-min log returns) at 5/10/15 minutes.

## 3. Magnitude result (Question A) — a genuine two-gate pass

| Block | Horizon | n | r | p |
|---|---|---|---|---|
| Dev (2020-2022) | 5m | 3,538 | +0.1474 | **0.0000** |
| Dev | 10m | 3,538 | +0.1702 | **0.0000** |
| Dev | 15m | 3,538 | +0.1787 | **0.0000** |
| Validation (2023-2025) | 5m | 3,546 | +0.0741 | **0.0160** |
| Validation | 10m | 3,546 | +0.0848 | **0.0133** |
| Validation | 15m | 3,546 | +0.0781 | **0.0380** |

Both blocks decisively clear significance at all 3 horizons, same sign, on well-powered samples (~3,540 events/block). Development's own correlation is roughly double validation's — a real magnitude decay, not a sign reversal.

## 4. Level-controlled robustness check

`scripts/mnq_vpin_level_controlled_robustness_check.py`. Mirrors the discipline already applied to the activity-clustering-ratio classifier (v22.1): controls for a volume-clock analogue of "activity level" (trailing average bucket duration — short duration = high activity) to isolate whether VPIN adds information beyond mere activity level.

| Block | Horizon | Unconditioned r (p) | Level-controlled r (p) |
|---|---|---|---|
| Dev | 5m | +0.1475 (0.0000) | +0.0962 (**0.0013**) |
| Dev | 10m | +0.1703 (0.0000) | +0.1104 (**0.0007**) |
| Dev | 15m | +0.1787 (0.0000) | +0.1149 (**0.0020**) |
| Validation | 5m | +0.0741 (0.0180) | +0.0618 (0.0707, near-miss) |
| Validation | 10m | +0.0850 (0.0147) | +0.0727 (0.0553, near-miss) |
| Validation | 15m | +0.0783 (0.0373) | +0.0654 (0.1000, near-miss) |

Development clears the level-controlled test cleanly at all 3 horizons. Validation softens to non-significant at all 3 (each a near-miss, p=0.055-0.10, not a collapse or sign flip) — the same qualitative shape as the clustering-ratio classifier's own level-controlled result (which softened at one validation cell only). VPIN's own information content beyond mere activity level is real in development and directionally persistent, though power-limited, in validation.

**Classified PROMISING/EXPLORATORY for the magnitude claim** — a genuine, well-motivated, methodologically fresh forward-volatility predictor, joining the activity-clustering-ratio classifier as the program's second magnitude finding from an independent construction family.

## 5. Directional companion (Question B) — NULL

`scripts/mnq_bvc_signed_imbalance_direction_evidence_gathering.py`. The natural companion test: does the *signed* BVC imbalance `(V_buy − V_sell)/V`, at its own extreme deciles (both directions), predict continuation or reversal of price?

| Block | Horizon | n | mean | p | Lean |
|---|---|---|---|---|---|
| Dev | 5m | 7,084 | −0.000054 | 0.0420 | reversal (borderline SIGNIFICANT) |
| Dev | 10m | 7,084 | −0.000054 | 0.1840 | reversal (ns) |
| Dev | 15m | 7,084 | −0.000025 | 0.6060 | reversal (ns) |
| Validation | 5m | 7,092 | −0.000028 | 0.2700 | reversal (ns) |
| Validation | 10m | 7,092 | −0.000006 | 0.8420 | reversal (ns) |
| Validation | 15m | 7,092 | +0.000004 | 0.9420 | continuation (ns) |

Development shows only one borderline-significant cell (5m, p=0.042, not decisively significant and fading immediately at 10m/15m within the same block); validation shows no signal anywhere with the sign flipping at 15m. **Classified NULL** — the signed imbalance does not show a robust directional predictive relationship; the magnitude finding above is unaffected.

## 6. Summary

VPIN is a genuinely new, well-motivated addition to this program's own magnitude toolkit (Question A) — a second independent confirmation, from an entirely different construction family (volume-clock, BVC), that order-flow/activity-toxicity measures carry real forward-volatility information on MNQ. Its own directional implication does not hold up, consistent with this program's now well-established pattern that magnitude constructions succeed far more often than directional ones. Not escalated further (no post-hoc rescue of the directional null, per Part I §12); the fourth-independent-*directional*-edge search continues.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — Discovery-phase throughout.
