# PRE-REGISTRATION ML-005: ML-004 redone on Databento data only

Written 2026-11-04, before any result. Owner decision v24.5: Databento data only; the Dukascopy 2012-19 CFD is excluded. ML-004's frozen model was trained on that CFD, so it is **retired** and the experiment is repeated inside Databento MNQ 2020-2025.

**Unchanged from ML-004:**
- events: MID + TOP opening moves (`odm1t_mid_tier.tiers`);
- label: the frozen ODM1-T trade R;
- features: `engine.ml.features.ALL`;
- models: ridge and LightGBM with fixed settings;
- threshold: the purged-OOF rule;
- the OPEN-ONLY comparison.

**Validation (walk-forward inside Databento):**
- W1: train 2020-2022 → test 2023-2025;
- W2 (reverse): train 2023-2025 → test 2020-2022;
- CPCV over 2020-2025: 6 groups (about one year each), 2 test groups, 15 splits, purge plus a 1-session embargo.

**Honesty notes:**
- 2020-25 is inspected data: ODM1 was discovered on it and ML-004's reverse model trained on it. So this is not an untouched test. It checks whether the ML-004 pattern holds inside the trusted data alone.
- Each half has only about 480 events, so the power is low.
- The final test is S1 (forward).

**Pass bar (one model class; 2 tried):**
1. FULL mean R per trade > the TOP rule's mean R in W1 and W2.
2. FULL total R per year ≥ the TOP rule's total R per year in W1 and W2.
3. FULL mean R > OPEN-ONLY mean R in W1 and W2.
4. CPCV: FULL beats the TOP rule's mean R in ≥ 70% of splits.

**Forward shadow:** a ridge fitted on all of 2020-2025, with its threshold from purged OOF on 2020-2025, replaces the retired model in the shadow tracker, whatever the result. Its status follows the result. It never trades.

Also reported (descriptive): ODM1-T mean R by year, 2020-2025, on Databento only.
