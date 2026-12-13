# MNQ Multi-Day Extreme-Move Reversal (HIGH-Volume): Volume-Cutoff Threshold Robustness

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.153)
**Status:** Budget-free Discovery-phase diagnostic on an already-tested Discovery-phase candidate. Not a pre-registered hypothesis. MNQ-OHLC ledger unaffected (2/60 used).

## 1. Motivation

Per the owner's own explicit instruction to keep the strongest existing candidates moving through their final checks: this program's own strongest MARGINAL MNQ lead (the multi-day extreme-move reversal, HIGH-volume-conditioned, 3-day hold — v22.128-135) has already had its holding period swept (v22.132) and its combinatorial-path stability checked (CPCV, v22.135), but its own volume-conditioning CUTOFF has so far only ever been tested at a single, fixed top-tercile (33rd-percentile) split. Per Part I §11/Part II §II.7's own threshold-artifact-risk discipline, this checks whether the finding depends on that exact cutoff or holds under reasonable perturbation.

## 2. Construction

`scripts/mnq_multiday_extreme_move_highvol_threshold_robustness.py`. Reuses the identical 3-day-window extreme-move event population, causal 3-day accompanying-volume z-score, and 3-day hold verbatim. Sweeps the "HIGH volume" cutoff across five reasonable thresholds — top 50%, 40%, 33% (the original), 25%, 20% of each event's own volume-z distribution — pooled across the full 2020-2025 sample (matching the pooling convention used for `MNQ_CAA1`'s own 12-cell parameter grid, v22.9; out-of-sample generalization is already separately established via the dev/validation split and CPCV).

## 3. Result — a clean pass

298 total extreme-move events pooled 2020-2025.

| Cutoff | n | MFE/MAE | mean net P&L | p | Win rate |
|---|---|---|---|---|---|
| top 50% | 149 | 1.288 | +92.6pt | 0.0113 | SIGNIFICANT | 55.7% |
| top 40% | 119 | 1.280 | +95.3pt | 0.0327 | SIGNIFICANT | 56.3% |
| **top 33% (original)** | **99** | **1.441** | **+131.0pt** | **0.0173** | **SIGNIFICANT** | **60.6%** |
| top 25% | 75 | 1.413 | +116.7pt | 0.0253 | SIGNIFICANT | 60.0% |
| top 20% | 60 | 1.259 | +83.3pt | 0.2120 | not significant | 55.0% |

**All 5 cutoffs are positively signed, no exceptions; 4 of 5 are individually significant** (the one miss, the tightest 20% cutoff, has the smallest sample, n=60, and its own MFE/MAE ratio remains favorable at 1.259 — a power limitation, not a sign reversal). The originally-chosen top-tercile (33%) sits comfortably within the stable region, and is in fact the single best-performing cutoff of the grid by both MFE/MAE (1.441) and mean net P&L (+131.0pt) — not an isolated fragile peak the finding depends on.

## 4. Interpretation

A clean threshold-artifact-risk pass, matching the standard already applied to `MNQ_CAA1`'s own 12-cell parameter grid (v22.9) and `XAUUSD_ARLB1`'s own 8-cell window grid (v22.69). Combined with the already-established two-gate pass, 5/6-year replication, favorable/confirmed-cost-net MAE/MFE, and 10/10 CPCV path-signing, this candidate's own evidentiary record is now essentially complete on every dimension this program's methodology can check without formal pre-registration. Classification remains **MARGINAL** (validation's own individual cell at the original cutoff does not independently clear significance, n=52 there specifically) — this diagnostic strengthens confidence in the construction's own stability without itself changing that classification, consistent with Part I §10's own standard that consistency checks corroborate but never substitute for independent out-of-sample significance.

Full pytest suite reconfirmed 270 passed. Not logged against any variant budget — diagnostic on a Discovery-phase candidate.
