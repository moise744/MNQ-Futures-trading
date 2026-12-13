# PRE-REGISTRATION ML-004: meta-model trained on the real ODM1-T trade outcome

Written 2026-11-04, before any result. Motivation (ML-003): the 2R-target label cuts off the trend days that make ODM1-T's money, so ML was asked the wrong question. Here the label is the **actual ODM1-T trade result**.

- **Events:** every session whose |09:30 → 09:34 move| is above the causal 1/3 quantile (MID + TOP tiers, `scripts/odm1t_mid_tier.tiers`, unchanged). Entry at the 09:35 open in the move's direction.
- **Label:** the ODM1-T outcome from the frozen engine (`scripts/odm1t_levers.sim/net_bp`: stop 1R, chandelier trail 1R behind the best close, exit 15:59), in R = net bp / (0.25 × ADR20). Equal-risk sizing, so R is money per unit of risk. Boundary: the TOP-tier mean must reproduce v23.194 (+0.1963 / +0.1355R).
- **Features:** `engine.ml.features.ALL` at the 09:34 close (same as ML-002/003).
- **Models:** ridge and LightGBM with the ML-002 fixed settings; purged 5-fold OOF threshold rule as ML-002; train on one era, test once on the other, both directions. **OPEN-ONLY** variant (open5, open5_rank).
- **Comparisons:** the TOP rule (= ODM1-T today), the TOP + MID rule (trade every event), OPEN-ONLY.
- **CPCV** within each era (6 groups, 2 test groups, purge + 1-session embargo).

## Pass bar (for one model class; 2 classes tried, disclosed)
1. FULL mean R per trade > the TOP rule's mean R, in both directions.
2. FULL total R per year ≥ the TOP rule's total R per year, in both directions (it must not just trade less).
3. FULL mean R > OPEN-ONLY mean R, in both directions.
4. CPCV: FULL beats the TOP rule's mean R in ≥ 70% of splits within each era.

A pass makes it EXPLORATORY → a forward-only candidate (ODM1 family, so S2 is opened; the final test is S1). No rescue.
