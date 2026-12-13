# PRE-REGISTRATION ML-001 (baselines) and ML-002 (meta-labeling), v24 phases 2-3

Written 2026-11-04, before any result. Governed by RESEARCH_RULES.md §36. Infrastructure: `engine/ml/` (tests `tests/test_ml_infra.py`, 6 hand-built cases pass).

## Common definitions
- **Data:** era A = USATECH CFD 2012-19 RTH; era B = MNQ 2020-25 RTH; frozen-quote sessions dropped. 2026 is not loaded.
- **Risk levels (1 micro):** $10, $15, $25, $60, $120 → stops of 5 / 7.5 / 12.5 / 30 / 60 pt at the reference price (the last era-B close), expressed in bp so every era uses the same relative distance. Cost 1.5 pt in bp at the same price.
- **Label:** triple barrier, target 2R, stop-first inside a bar, gap fills at the open, net R after cost.
- **Primaries (frozen rules that propose trades):**
  - **P1 OPEN:** every session; side = sign(09:30 open → 09:34 close); entry at the 09:35 open; time barrier 15:59. ODM1 (top tercile) is reported as a subset.
  - **P2 MOM30:** decisions at the closes of 09:59, 10:29, ..., 14:59 (11 per day); side = sign of the last 30-minute return; entry at the next open; time barrier 90 bars later (at most 15:59).
  - **P3 REV30:** as P2 with the opposite side.
- **Trading simulation:** one position at a time per day; an event is taken only if its entry is after the previous exit.

## ML-001: baselines (no model)
Every primary at every risk level, both eras: trades, mean net R, $/trade, win rate, by sub-period. Descriptive; it tells the meta-model what it starts from.

## ML-002: meta-labeling
- **Features:** `engine.ml.features.ALL` (22 price-only + 4 daily CBOE layers), all causal and scale-free.
- **Models (fixed hyperparameters, no search in this round):**
  - M-LIN: ridge regression on standardised, median-imputed features;
  - M-GBM: LightGBM regression (Huber loss, 200 trees, learning rate 0.03, 15 leaves, min 100 samples per leaf, feature fraction 0.8, bagging 0.8).
- **Target:** net R. **Sample weights:** average label uniqueness within a day.
- **Training:** era A only. Purged 5-fold CV (purge overlapping labels, embargo 1 session) gives out-of-fold predictions.
- **Threshold:** chosen on era-A out-of-fold predictions only, from the 50/70/80/90% quantiles of the prediction, maximising mean OOF net R × √n among thresholds with positive OOF mean. If none is positive, the model abstains (a NO-TRADE verdict).
- **Freeze, then one test on era B** with the frozen model and threshold.
- **Reverse direction (secondary):** train on B, test on A, with the same procedure.
- **Trials:** 3 primaries × 5 risks × 2 models × 4 thresholds = 120 (feeds DSR).

## Pass bar for a configuration (on the test era)
1. Mean net R > 0, with a day-clustered bootstrap 95% CI that excludes 0.
2. It beats the unfiltered primary's net R at the same risk.
3. It beats the 95th percentile of random selections of the same number of the primary's events (1,000 draws).
4. Both halves of the test era (2020-22 and 2023-25) are positive.
5. DSR > 0.95 across the 120 trials.

Also reported: trades per year; $ per trade and per year at 1 micro; winning months; max drawdown; the OOF era-A results.

No rescue: a failure is not re-tuned on era B.
