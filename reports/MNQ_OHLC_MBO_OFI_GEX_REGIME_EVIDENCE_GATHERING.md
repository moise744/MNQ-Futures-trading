# MNQ — Order-Flow Imbalance × GEX Regime (OHLC+MBO+options) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v20.0+)
**Data layer:** `OHLC+MBO+options` (Part I §3) — the first screen this cycle combining all three data types.
**Status:** Discovery-phase screen. Not a formal pre-registered hypothesis; consumes no variant budget.
**Script:** `scripts/mnq_mbo_ofi_gex_regime_evidence_gathering.py`

## 1. Motivation

Flagged as an untested candidate in the v20.7 synthesis: does raw intraday order-flow imbalance (v20.1, unconditioned: NULL) become informative once conditioned on the day's own dealer GEX regime (v20.3, OHLC+options: NULL but directionally consistent with theory)? Independently motivated — GEX-regime conditioning is a theory-driven refinement already used successfully as a construction pattern (v20.3), now applied to MBO order flow instead of price momentum; not a rescue of either prior null.

**Mechanism / named loser (Part II §II.6):** in a negative-gamma regime, dealers are short gamma and must trade *with* the prevailing direction to stay hedged — this dealer flow should *reinforce* aggressor order-flow imbalance's own predictive content. In a positive-gamma regime, dealers hedge counter-cyclically — this should *dampen or reverse* whatever raw predictive content order flow has on its own.

## 2. Construction and data-coverage limitation

Reuses the cached MBO extraction (`flow_2020.parquet`, `flow_2026_v2.parquet`) and the GEX loading/causal-lag utilities verbatim (Part II §II.8). Same 5-minute causal OFI as v20.1, split by the prior trading day's own GEX sign. Same disclosed MBO coverage gap as v20.1/v20.2 (only 2020 and Jan–May 2026 available) — both blocks reported independently, not a matched two-gate split.

## 3. Results

### 2020 (n=99,140 valid OFI bars)

| Regime | n days | Horizon | n | r | Direction | p |
|---|---|---|---|---|---|---|
| Negative-gamma | ~31 | 5m | 11,765 | +0.0050 | continuation | 0.8247 |
| Negative-gamma | | 10m | 11,765 | -0.0041 | reversal | 0.6373 |
| Negative-gamma | | 15m | 11,765 | -0.0122 | reversal | 0.2893 |
| Positive-gamma | ~228 | 5m | 87,370 | +0.0097 | continuation | 0.0353 |
| Positive-gamma | | 10m | 87,365 | +0.0103 | continuation | 0.0527 |
| Positive-gamma | | 15m | 87,360 | +0.0056 | continuation | 0.3393 |

### 2026 Jan–May (n=40,507 valid OFI bars)

| Regime | n days | Horizon | n | r | Direction | p |
|---|---|---|---|---|---|---|
| Negative-gamma | ~8 | 5m | 3,128 | -0.0314 | reversal | 0.1173 |
| Negative-gamma | | 10m | 3,128 | -0.0536 | reversal | 0.0520 |
| Negative-gamma | | 15m | 3,128 | -0.0718 | reversal | 0.0367 |
| Positive-gamma | ~97 | 5m | 37,374 | -0.0072 | reversal | 0.2780 |
| Positive-gamma | | 10m | 37,369 | -0.0022 | reversal | 0.7807 |
| Positive-gamma | | 15m | 37,364 | +0.0057 | continuation | 0.4700 |

## 4. Interpretation

**Neither block matches the predicted mechanism, and the two blocks disagree with each other.** In 2020, the (weak) significant result is in the *positive*-gamma regime (5m, p=0.0353, continuation) — the regime the mechanism predicted should show *less*, not more, signal — while negative-gamma shows nothing, mixed-signed. In 2026, the (weak) significant result is in the *negative*-gamma regime (15m, p=0.0367, reversal) — the regime the mechanism predicted should show continuation, not reversal — while positive-gamma shows nothing.

**The negative-gamma subsample is severely underpowered in both blocks** — only ~31 days in 2020 and just ~8 days in 2026, consistent with the earlier v20.3 finding that negative-gamma is intrinsically rare on MNQ/Nasdaq-100 (confirmed a third time now). The 2026 negative-gamma "significant" result in particular rests on essentially a handful of days and should not be treated as informative on its own.

**Classification: NULL.** No coherent support for the predicted mechanism; the marginal, inconsistent, opposite-signed near-misses in each block are consistent with noise given the severe power limitation on the negative-gamma side, not with a real conditional effect. Not escalated.

## 5. Session status

This closes the specific MBO+GEX combination flagged as untested in the v20.7 synthesis. Combined with the earlier six screens (v20.1–v20.6) and this one, **seven distinct MBO/options-involving combinations have now been tested this cycle**, with a consistent record of NULL/MARGINAL/REJECTED results and no candidate reaching SUPPORTED or genuinely replicated PROMISING/EXPLORATORY status.
