# MNQ Phase 6 — Hypothesis HHH Results: NOT SUPPORTED — Dev Block Strongest Yet, But the Filter Starved the Validation Sample

**Result: NOT SUPPORTED — the agreement filter produced the strongest dev-block result in the whole "rates
channel" family (Sharpe +0.2717), but was restrictive enough to leave only 14 qualifying days in the
validation block — far too few to draw any conclusion either way.** Executed exactly as pre-registered in
`reports/PHASE6_HYPOTHESIS_HHH_PREREGISTRATION.md`. Script:
`scripts/phase6_hypothesis_hhh_agreement_filter_mnq.py`. **This was the final trial in the MNQ track's
85-trial variant budget.**

## 1. Result

| Block | n | r | p | Mean edge (pts) | Sharpe |
|---|---|---|---|---|---|
| Dev (2020-2023) | 206 | +0.2280 | 0.0040 | +62.16 | **+0.2717** |
| Validation (2024) | **14** | −0.0126 | 0.9420 | −11.13 | −0.0607 |

**Gate 1 (dev correlation): PASS. Gate 2 (dev cost floor): PASS. Gate 3 (validation correlation): FAIL.**
Decision: **NOT SUPPORTED**.

## 2. The failure mode: an uninformative test, not a genuine reversal

The agreement filter (requiring both the breakeven leg and the raw real-yield leg to point the same
direction) cut FFF's already-thin validation sample (52 days) down to just **14 days**. The validation-block
confidence interval (−0.5413 to +0.5440) spans essentially the entire possible range of a correlation
coefficient — this is not evidence the effect is absent, it is a test with almost no statistical power at
all. The point estimate happens to be slightly negative, but at n=14 that carries no real weight.

## 3. Interpretation

The dev-block result is genuinely the strongest of the three "rates channel" trials this session (FFF, GGG,
HHH) — Sharpe 0.2717 vs. FFF's 0.1933 and GGG's 0.1350 — consistent with the idea that requiring both proxies
to agree does filter toward cleaner, more real-yield-driven days. But this comes at the cost of a much smaller
sample, and the validation test as designed simply could not resolve whether that dev-block strength
generalizes. This is an honest, disclosed limitation of the specific filter construction, not evidence against
the underlying mechanism.

## 4. Disposition — the rates-channel family, taken together

Three trials (FFF, GGG, HHH) all tested variations on the same underlying idea (rates moves → MNQ's
long-duration growth-stock discount rate) and all three closed NOT SUPPORTED, for three different specific
reasons: FFF (pure power on a thin validation sample), GGG (partial out-of-sample shrinkage on a
well-powered sample), HHH (the agreement filter starved the validation sample even further). **None of the
three is elevated to a finding.** Per RESEARCH_RULES.md 0.7's discipline, this is not chased with a fourth variant —
the MNQ budget is now exhausted regardless. The family as a whole is disclosed as a suggestive, unresolved
pattern (three correctly-signed, dev-significant, cost-clearing results, no clean validation confirmation) —
a reasonable candidate for RESEARCH_RULES.md 0.22 reopening once a materially larger post-2023 sample exists, not
reopened now.

## 5. Variant budget

**Final trial. MNQ track: 85 of 85 used. 0 remaining. The 85-trial budget declared in RESEARCH_RULES.md v17.6 is now
fully exhausted.** Any further MNQ hypothesis requires the owner's own explicit decision to raise the ceiling
again, per the same precedent established at v17.3, v17.4, and v17.6.
