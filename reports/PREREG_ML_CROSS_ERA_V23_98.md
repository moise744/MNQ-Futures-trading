# PREREG v23.98: Machine learning trained on 2012-19, tested once on MNQ 2020-25 (cross-era)

**Written 2026-10-11, before running.**

**Question (owner income objective, "any method"):** can a model learn something from the 2013-2019 Nasdaq-100 CFD that still works on MNQ 2020-2025? The model never sees 2020-25 during training.

**Honest caveat:** the 2020-25 era is inspected data (many earlier screens used it), and some features came from earlier work on it. So a pass is evidence, not confirmation. A failure is informative.

## Features
All are known before the decision time. Daily series are used at the prior day's close.

| # | Feature |
|---|---|
| f1 | Prior RTH return (open → close) |
| f2 | Prior RTH range ÷ its 20-day mean |
| f3 | Prior close location (close − low) / (high − low) |
| f4 | 5-session return (prior closes) |
| f5 | 20-session return |
| f6 | Today's gap (09:30 open vs prior 15:59 close) |
| f7 | Prior last-half-hour return (15:29 → 15:59) |
| f8 | Day of week (0-4) |
| f9 | VIX prior close, z vs the prior 250 days |
| f10 | VIX / VIX3M prior close |
| f11 | COR3M prior close, z vs the prior 250 days |
| f12 | 20-session realised volatility of RTH returns |

For **T2** only, two more: **f13** morning return (09:30 → 11:59) and **f14** morning range ÷ its 20-day mean.

## Targets and trades
- **T1:** direction of 09:31 open → 15:59 close. Decision at 09:31.
- **T2:** direction of 12:00 open → 15:59 close. Decision at 12:00.
- **Trade:** long if the predicted up-probability > 0.53, short if < 0.47, else flat. Net of costs: 0.942 bp in era A; 1.5 points in era B.

## Models
Fixed hyperparameters; **no search** (to avoid overfitting):
- **M1:** logistic regression on standardised features (C = 1.0).
- **M2:** gradient boosting (`HistGradientBoostingClassifier`: max_depth 3, learning_rate 0.05, max_iter 200, l2_regularization 1.0, random_state 0).

## Protocol
1. **Sanity check inside era A:** train 2013-2016, test 2017-2019.
2. **The one-shot cross-era test:** train on all of 2013-2019, freeze, predict 2020-2025.

## Pass criteria
Per model × target (4 tests, Holm):
- era-B net mean per trade > 0 in **both** 2020-22 and 2023-25;
- one-sided p < .05 after Holm;
- net mean above the 95th percentile of 1,000 random-direction placebos on the same trade days.

Also reported: AUC, trades per year, $ per trade and per day on 1 MNQ micro, daily Sharpe.

## No rescue
No feature, threshold or hyperparameter changes after seeing the results.
