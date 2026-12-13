# PRE-REGISTRATION ML-006: "skip only the worst days" (soft meta-filter on ODM1-T)

Written 2026-11-05, before any ML-006 number. Databento MNQ 2020-2025 only (owner rule v24.5).

**Why this is a new experiment, not a rescue of ML-005.** ML-005's ridge ranked days well (better R per trade in both walk-forward halves, CPCV 80%), but its ML-002 threshold rule (OOF quantiles 0.5-0.9, maximise mean×√n) kept only the top 5-25% of days, so it lost on total R. The reason for that failure (over-selectivity with about 480 training events) was written down in ML-005's result before this design. ML-006 changes the **decision rule**, which makes it a new ID per §36.8. It does not change the label, features or model.

**Unchanged from ML-005:**
- label: the frozen ODM1-T trade R;
- features: `engine.ml.features.ALL`;
- model: ridge, alpha 10 (fixed; LightGBM is not tried again: it failed ML-003/004/005);
- training events: MID + TOP opening moves (`odm1t_mid_tier.tiers`), uniqueness weight 1.

**New decision rule (fixed now):**
- **Arm A (primary): trade the rule's own days (TOP), but skip the worst fraction q of them.** The threshold is the q-quantile of the purged 5-fold OOF predictions on the *training* TOP events. On the test half, take a TOP event if its prediction is above that threshold. **Primary q = 0.30.** q = 0.20 and 0.40 are reported as robustness (neighbours, §19), not as alternatives to pick from.
- **Arm B (secondary, descriptive): free choice at equal trade count.** Among MID + TOP test events, take those whose prediction is above the OOF quantile that keeps the same share of training events as the TOP share (so the trade count matches the rule). This asks whether the model picks better days than "top tercile of the opening move" when it is not allowed to trade less.

**Validation:**
- W1: train 2020-2022 → test 2023-2025;
- W2: train 2023-2025 → test 2020-2022;
- CPCV over 2020-2025: 6 groups, 2 test groups, 15 splits, purge plus a 1-session embargo.

**Pass bar (Arm A, q = 0.30; all must hold):**
1. Total R per year ≥ the TOP rule's in W1 and in W2.
2. Mean R per trade > the TOP rule's in W1 and in W2.
3. CPCV: total R of the filtered TOP days ≥ the TOP rule's total R in ≥ 70% of the 15 splits.
4. Monthly (W1 and W2 test halves pooled, one micro): share of winning traded months ≥ the rule's, and worst month no worse than the rule's.
5. Neighbours: q = 0.20 and 0.40 also satisfy bars 1-2 in both halves (not threshold-fragile).

**Trials:** 3 q values × 2 walks + 15 CPCV fits (Arm A); Arm B 2 fits. Added to the ML family count.

**Honesty notes:** 2020-25 is inspected data (ODM1 was found on it; ML-005 trained on it). A pass makes the soft filter a **forward-shadow candidate only**; the test is S1. A fail ends the meta-filter line on owned data, and the plain ODM1-T rule stays.

**If it passes:** a ridge fitted on all of 2020-2025 with its q = 0.30 OOF threshold is frozen as `reports/ml/models/ML-006-SKIP30/` and recorded beside ML-005-LIN in the shadow tracker. It never trades.
