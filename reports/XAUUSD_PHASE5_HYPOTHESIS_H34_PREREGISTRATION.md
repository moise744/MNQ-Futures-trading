# XAU/USD Phase 5 — Hypothesis H34 Pre-Registration: Extreme Managed-Money Positioning-CHANGE Reversal

**Track:** XAU/USD. **Phase:** 5 — a genuinely distinct construction from the closed Hypothesis H26 (extreme
positioning *level*, percentile-ranked): this tests extreme *week-over-week change* in Managed Money net
positioning — a flow/momentum-in-positioning signal, not a level/extremity signal. Reuses the already-acquired
CFTC COT dataset (`data/cot_gold/gold_cot_2010_2018.csv`, built for H26), no new data acquisition. **Status:**
FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Source, mechanism, and named loser

H26 tested whether extreme *levels* of Managed Money positioning (relative to trailing history) predict
reversal — falsified decisively (p=0.996). A distinct, separately well-documented COT-based trading heuristic
tests extreme *changes* in positioning instead: a rapid, large week-over-week buildup (or unwind) in net
speculative positioning is commonly cited as a crowding-fragility signal in its own right, independent of
whether the resulting *level* itself is extreme — a fast build can occur from a moderate starting level and
still represent a large, potentially unsustainable shift in one-sided flow. This is a genuinely different
statistic (a first-difference/flow measure) from H26's level-percentile construction, not a relabeling of the
same test — confirmed by checking their empirical relationship before treating this as independent: the
correlation between the week-over-week change series and the level-percentile series is a description-only
check reported in the results (not a precondition for testing), consistent with the discipline already applied
before H26's own Swap Dealer variant was declined for insufficient independence.

**Named loser**: participants who chase a rapid, large week-over-week buildup in speculative positioning
(buying because others are aggressively buying, or vice versa) without recognizing that the pace of the shift
itself — not just the resulting level — signals a crowded, fragile trade vulnerable to reversal once the
buildup's own momentum exhausts.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

Identical to H26 — positioning/institutional-flow mechanism at COT's own natural weekly cadence.

## 3. Signal definition — fixed before any result is computed

**Data**: `data/cot_gold/gold_cot_2010_2018.csv` (built for H26) + XAU/USD gold price data, identical sample
period **2010-01-01 → 2018-12-31** (matching H26's own disclosed data-availability constraint — the
Disaggregated COT report format doesn't exist before 2010).

1. `net_managed_money[week]` (already in the dataset).
2. `wow_change[week] = net_managed_money[week] - net_managed_money[week-1]`.
3. `change_pctl[week]` = the trailing 104-week (2-year) **causal** percentile rank of `wow_change[week]`
   (matching H26's own lookback window, not re-chosen).
4. **Extreme-buildup weeks**: `change_pctl >= 0.80`. **Extreme-unwind weeks**: `change_pctl <= 0.20`.
5. `regime[week] = +1` (extreme buildup) or `-1` (extreme unwind).
6. `forward_return[week] = gold_close(next COT report week) - gold_close(current COT report week)`.
7. `signed_reversal_return[week] = -regime[week] * forward_return[week]`.

## 4. Statistical test and decision rule — sign-gated per the H4 lesson

**Gate 1**: `block_bootstrap_mean(signed_reversal_return, block_size=3, n_bootstrap=2000, seed=0)` vs. null=0.
Requires **both** p<0.05 **and** a positive mean.

**Gate 2** (only if Gate 1 passes): mean `signed_reversal_return` vs. mean worst-case round-trip spread cost
(gold's own spread on the report-week and forward-week bars, identical construction to H26).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

**DSR check mandatory**, against the full cumulative trial population (34 trials once logged).

## 5. Variant-budget logging

`hypothesis_id="XAU_H34_managed_money_change_reversal"`, phase 5, trial 34 of the declared 50 — 16 remain after
this one.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different lookback window, threshold, or testing the Swap Dealer category's own week-over-week change
(distinct from H26's already-declined level-based Swap Dealer variant, though subject to the same
independence check before being pursued) would each be a new, separately-logged variant — not pursued here
without a fresh, independent justification.
