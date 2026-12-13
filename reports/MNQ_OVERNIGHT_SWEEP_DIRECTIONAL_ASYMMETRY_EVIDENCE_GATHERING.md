# MNQ Overnight-Sweep Directional Asymmetry — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.285)
**Status:** Track B, OHLC-native price-structure search per owner redirect (2026-09-10). Budget-free Discovery-phase screen, no variant budget consumed. **NULL for the pre-registered discrimination hypothesis — contradicted, not merely unconfirmed.**

## 1. Motivation

A genuinely fresh, independently-motivated split of the already-tested overnight-level sweep-failure-reclaim candidate (v21.6, MARGINAL — the best MAE/MFE ratio among the ACTIVE-list mechanisms). Not a rescue of the pooled result (Part I §12) — directional asymmetry is independently motivated by MNQ's own well-documented long-term upward drift (the Nasdaq-100): a downside sweep plausibly triggers more forced, leveraged-long liquidation (a stronger, more mechanical stop-hunt-reversal dynamic) than an upside sweep, which is more likely to reflect newly-informed buying that persists rather than reverses.

**Pre-registered prediction**: DOWN-SWEEP (faded long) should show the stronger effect. UP-SWEEP (faded short) tested with equal seriousness.

## 2. Construction

`scripts/mnq_overnight_sweep_directional_asymmetry_evidence_gathering.py`. Reuses v21.6's own `compute_overnight_levels`, `to_rth`, and `find_sweeps_and_reclaims` verbatim; splits the already-computed reclaim events by direction (up-sweep faded short vs. down-sweep faded long).

## 3. Result

| Block | Subset | n | 5m | 10m | 15m | MFE/MAE (15m) |
|---|---|---|---|---|---|---|
| Development | UP-SWEEP (short) | 365 | p=0.0567 | **p=0.0473 (SIG)** | **p=0.0180 (SIG)** | 1.317 |
| Development | DOWN-SWEEP (long) | 353 | p=0.8300 | p=0.3600 | p=0.2373 | 0.981 |
| Validation | UP-SWEEP (short) | 371 | p=0.2127 | p=0.1113 | p=0.5167 | 1.101 |
| Validation | DOWN-SWEEP (long) | 340 | p=0.2160 | p=0.8967 | p=0.7967 | 0.915 |

**The pre-registered prediction is CONTRADICTED, not merely unconfirmed**: it is the UP-SWEEP (faded short) subset that shows the real development-block effect (significant at 10m/15m, favorable MFE/MAE ratio 1.317) — the DOWN-SWEEP subset shows nothing in either block, and its own MFE/MAE ratio sits at or below parity throughout (0.981 dev, 0.915 validation). Validation does not confirm the UP-SWEEP effect either (no significant cell, point estimate flips sign at 10m/15m), though its own MFE/MAE ratio (1.101) stays mildly favorable.

## 4. Classification

**NULL for the pre-registered discrimination hypothesis** — the mechanism's own predicted asymmetry is contradicted (the up-sweep subset, not the down-sweep subset, carries whatever real effect exists). Does not alter v21.6's own pooled MARGINAL classification, which stands unchanged. The UP-SWEEP subset's own consistently-favorable MFE/MAE ratio across both blocks (1.317, 1.101) is disclosed as a mild texture worth noting, not escalated (statistical significance does not survive to validation).

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
