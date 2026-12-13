# MNQ Roll-Spread-Spike × Activity-Clustering-Ratio Conditioning — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.305+)
**Status:** Track B, OHLC-native microstructure search. Budget-free Discovery-phase screen, no variant budget consumed. **NULL for the discrimination hypothesis.**

## 1. Motivation

A fresh combination of two already-established classifiers: the Roll-spread-spike direction screen (v22.302, MARGINAL) conditioned on the already-validated activity-clustering-ratio classifier (v22.1, PROMISING/EXPLORATORY, magnitude only). Tests whether a liquidity-shock event is more informative when it also coincides with a bursty, self-exciting activity regime (the book's own "market-maker panic" account, per the v22.0 synthesis).

**Pre-registered hypothesis, both tested equally**: HIGH-clustering (bursty) spikes favor a STRONGER reversion than LOW-clustering (ordinary) spikes.

## 2. Construction

`scripts/mnq_roll_spread_spike_clustering_conditioning_evidence_gathering.py`. Reuses v22.302's own Roll-spread-spike `build_signal()` and v22.1's own clustering-ratio `build_signal()` verbatim, joined on the shared RTH index. Spike events split into HIGH/LOW-clustering by a median split computed on the spike-event population itself. Standard dev 2020-2022/validation 2023-2025 split.

## 3. Result

**Development**: HIGH-clustering leans reversion at all 3 horizons (none significant, closest 15m p=0.3267); LOW-clustering leans continuation at all 3 horizons (none significant).

**Validation**: HIGH-clustering leans reversion at all 3 horizons, **15m SIGNIFICANT (p=0.0147)**; LOW-clustering leans reversion at 5m/10m/15m, none significant.

The HIGH-clustering 15m cell hits the dev-insignificant/validation-significant same-sign asymmetry Part I §10 flags for immediate escalation — checked before any conclusion was drawn.

## 4. Year-by-year replication (HIGH-clustering, 15m)

`scripts/mnq_roll_spread_spike_clustering_replication_by_year.py`.

| Year | n | mean | p | Lean |
|---|---|---|---|---|
| 2020 | 4,594 | −0.000068 | 0.2613 | reversion |
| 2021 | 4,639 | +0.000005 | 0.8800 | **continuation (dissent)** |
| 2022 | 4,665 | −0.000024 | 0.6120 | reversion |
| 2023 | 4,616 | +0.000020 | 0.5727 | **continuation (dissent)** |
| 2024 | 4,654 | −0.000049 | 0.1633 | reversion |
| 2025 | 4,634 | −0.000059 | 0.0867 | reversion |

Only 4 of 6 years lean reversion; none individually significant. Critically, 2023 — one of the three years pooled into the validation block that showed the "significant" reading — actually leans the opposite direction. The pooled validation significance does not survive year-by-year scrutiny at all.

## 5. Classification

**NULL for the discrimination hypothesis** — the activity-clustering-ratio classifier does not reliably discriminate the Roll-spread-spike's own directional lean; the one significant pooled cell is not a reproducible per-year effect. Does not alter v22.302's own MARGINAL classification for the unconditioned Roll-spread-spike screen, which stands unchanged.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used).
