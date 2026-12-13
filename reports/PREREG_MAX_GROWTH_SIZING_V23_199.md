# PRE-REGISTRATION v23.199: maximum-growth sizing for ODM1-T under an owner-accepted ruin cap

Written 2026-10-24, before any number. Owner: "high return, do all risk, but do all we can to gain more". Start $500 (results scale; ruin = falling to 25% of the start, i.e. $125).

**Configurations (frozen rules only):**
- **C0** ODM1-T at base f;
- **C1** ODM1-T-ADD at base f (the second unit is added at +1R with the same f);
- **C2** ODM1-T-ADD with VXN scaling: f × clip(median VXN / prior VXN, 0.5, 2).

**Grid.** Base f ∈ {3, 4, 5, 6, 7, 8, 10, 12}%. Every combination of configuration and f is evaluated: 3 × 8 = 24 cells.

**Evaluation.** 36 months, 10,000 common whole-month bootstrap paths per era (as in v23.198). Reported for every cell:
- median;
- 10% worst / 10% best;
- P(≤ 25% of start);
- realistic-edge versions (−0.06R per unit).

**Selection (era A, 2012-19).** The cell with the highest median whose ruin is ≤ 10% under the realistic edge (the owner accepts more risk than before, but not a coin-flip of losing the account).

**Validation (era B, 2020-25).** The selected cell, applied unchanged:
- its median ≥ the v23.184 recommendation (C1 at 3.5%);
- realistic ruin ≤ 10%.

PASS only if both hold.

**Also reported:**
- the growth-maximising f per configuration in each era (backtest vs realistic edge);
- the actual-order path.

**Rules for the result.** No rescue. Era B is not untouched for this family (disclosed); any result is forward-only.
