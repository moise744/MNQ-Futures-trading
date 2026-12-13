# XAU/USD Phase 5 — Hypothesis H25 Pre-Registration: Asymmetric Gold Reaction to Large Oil Shocks

**Track:** XAU/USD. **Phase:** 5 — a distinct, literature-motivated follow-up to H24, not a parameter re-run of it. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Why this is a genuinely different question from H24, not a retry

H24 tested a **linear, all-days, day-to-day** relationship between lagged oil returns and gold returns — falsified. The same literature search that motivated H24 specifically flagged a **nonlinear, asymmetric** finding: positive oil-price shocks have more pronounced effects on gold than negative ones — a qualitatively different claim a linear correlation test is not well-suited to detect (a linear correlation can be null even when a real, asymmetric relationship exists only in the tails). This tests the literature's own specifically-cited nonlinearity, restricted to genuine **shock** days (large moves), not H24's all-days construction — the literature's own framing is about oil-price *shocks*, not routine daily noise.

## 2. Mechanism, named loser, and sign — directionally predicted, sign-gated per the established pattern

A large **positive** oil shock (a sudden, sizable jump in energy prices) plausibly triggers an immediate, disproportionate inflation-expectations repricing (energy costs are a highly visible, immediately-felt inflation input), while a large **negative** oil shock (an oil price collapse) is more often read as a demand/growth-shock signal — deflationary or growth-negative rather than straightforwardly gold-supportive — producing an asymmetric response. **Named loser**: participants who apply a naive linear "oil up, gold up; oil down, gold down" model uniformly, missing the size and sign-dependent asymmetry the literature documents.

## 3. Construction — frozen, no parameter search

1. Reuses H24's own `oil_return_lag1` and `gold_return` series (2008-01-01 → 2018-12-31, same construction, same data).
2. **Shock threshold**: a trailing 60-trading-day standard deviation of `oil_return`, `oil_shock_std[t]` (causal — computed through `t-1`, never including the shock day itself).
3. **Positive-shock group**: days where `oil_return_lag1[t] >= 1.0 * oil_shock_std[t]`. **Negative-shock group**: days where `oil_return_lag1[t] <= -1.0 * oil_shock_std[t]`. Routine days (neither) are excluded from this specific test — a stated, disclosed restriction, not a silent one.
4. `gold_reaction[t] = gold_return[t]` (raw, not sign-adjusted — the whole point is to compare the two groups' own raw reactions).

## 4. Statistical test and decision rule — sign-gated (asymmetry direction predicted)

**Gate 1 (primary)**: `block_bootstrap_difference(gold_reaction | positive-shock group, gold_reaction | negative-shock group, block_size_a=3, block_size_b=3, n_bootstrap=2000, seed=0)`. Decision requires **both** p<0.05 **and** the difference being **positive** (positive-shock-day gold returns exceeding negative-shock-day gold returns, matching the literature's predicted asymmetry). A significant negative difference is FALSIFIED — wrong-signed.

**Gate 2** (only if Gate 1 passes): mean `gold_reaction` within the positive-shock group specifically, vs. mean worst-case round-trip spread cost (same construction as H24).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

**DSR check mandatory as part of this hypothesis's own results report**, per the standing requirement.

## 5. Variant-budget logging

`hypothesis_id="XAU_H25_asymmetric_oil_shock_gold_reaction"`, phase 5, trial 25 of the declared 50.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different shock threshold, a different lag structure, or testing the negative-shock group's own reaction as the primary claim (rather than the positive/negative asymmetry) would each be a new, separately-logged variant.
