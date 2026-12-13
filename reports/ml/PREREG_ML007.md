# PRE-REGISTRATION ML-007: Bayesian hyperparameter search inside the training half (Optuna)

Written 2026-11-05, after ML-006 (FAIL) and before any ML-007 number. Databento MNQ 2020-2025 only.

**Question:** ML-002 to ML-006 used hand-fixed settings. Does a properly tuned model (tuning done only inside the training half, §36.5) give a score that improves on ODM1-T?

**Fixed:** events MID + TOP; label ODM1-T trade R; features `ALL`; decision rule = ML-006 Arm A (trade TOP days, skip the worst 30% by score, threshold from training OOF). Walk-forward W1 (2020-22 → 2023-25) and W2 (reverse); tuning happens only inside each training half. CPCV 6/2: re-tuning inside each of the 15 splits is too costly, so **CPCV uses the settings tuned on all of 2020-2025** (disclosed: this leaks the settings into CPCV, which can only flatter the result).

**Search (per training half, per model class):**
- Optuna TPE sampler, seed 0, **40 trials** per class;
- ridge: alpha log-uniform 0.01-1,000;
- LightGBM (huber): num_leaves 4-31, min_child_samples 20-200, learning_rate 0.01-0.1 (log), n_estimators 50-400, colsample_bytree 0.5-1.0, reg_lambda 0-10, subsample 0.8;
- objective: Spearman correlation between the purged 5-fold OOF predictions (embargo 1 session) and R, on the training half's TOP events (the days the decision rule acts on);
- the class with the higher best objective is the **selected model** for that half; the other is reported only.

**Pass bar (selected model; ML-006 bars 1-5 unchanged):** total R/yr ≥ rule in W1 and W2; mean R > rule in W1 and W2; CPCV total ≥ rule in ≥ 70% of splits; monthly win share ≥ rule and worst month no worse; q 0.2/0.4 also pass bars 1-2.

**Trials:** 2 halves × 2 classes × 40 = 160 search trials + 1 all-data search (80) + 15 CPCV fits. ML family running total goes far above 500, so even a pass would carry a heavy DSR penalty and be forward-shadow only.

**Stop rule (stated now):** if ML-007 fails, the meta-filter line on owned data is closed. No further tuning, feature or threshold variants on these 895 events. The plain ODM1-T rule stays, and the ML-005 shadow keeps recording forward data.
