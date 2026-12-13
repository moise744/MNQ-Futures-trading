# XAU/USD Phase 5 — Hypothesis H13 Pre-Registration: Seasonal Physical-Demand Pattern

**Track:** XAU/USD. **Phase:** 5. **Status:** FROZEN before any result is seen. No change to anything below may be made after results are observed (RESEARCH_RULES.md 0.20). **Sharpest staleness-gate caution of any candidate tested so far** (Phase 1/4 both flagged this explicitly) — treated with corresponding extra rigor below, not tested more casually because it is "just" a practitioner folklore claim.

## 1. Candidate and honest scoping of the claim

Phase 1 candidate **#16** (seasonal demand patterns), ranked #13 in the Phase 4 queue. The commonly repeated practitioner version of this claim: physical gold demand strengthens ahead of the Indian wedding season and Diwali (roughly September–November jeweler restocking) and ahead of Chinese New Year (roughly January–February restocking), creating seasonal buying pressure.

**A genuine construction problem, stated honestly rather than glossed over**: Diwali and Chinese New Year both follow lunar calendars and shift year to year on the Gregorian calendar this project's data uses — precisely modeling the "true" festival-relative window would require a lunar-calendar lookup table and introduces real researcher-discretion risk (which exact window, centered how). **This pre-registration deliberately tests the *simplified, fixed-calendar-month* version of the claim as it is actually stated by practitioners** (Sept–Nov and Jan–Feb, fixed months, not lunar-shifted) — this is the honest scope of what is being tested, not a claim to have modeled the "true" underlying festival calendar precisely.

## 2. Mechanism, named loser, and sign (0.6, 0.7) — directionally predicted, sign-gated per the H4/H6/H7/H8/H12 lesson

Physical jewelers and wholesalers in India and China increase gold purchases ahead of wedding season and Lunar New Year to build inventory ahead of anticipated retail demand — predicting **elevated returns during the cited months** relative to other months. **Named loser**: market participants who transact without accounting for this predictable, calendar-driven physical-demand flow.

## 3. The regime-stability concern, operationalized as a secondary (non-gating) robustness check

Phase 1 explicitly flagged that financialized/paper demand's share of overall gold market activity has plausibly grown over the 23-year sample relative to physical demand, which could weaken or eliminate a once-real seasonal pattern in later years. **This is tested directly, not just noted**: the full-sample result (Section 6) is the sole decision-determining test, but a **secondary, non-gating** split-sample comparison (early half: 2003–2010 vs. late half: 2011–2018) is also reported, to show honestly whether any full-sample finding is stable across the two halves or concentrated in one — informative context, never used to override or adjust the pre-registered full-sample decision rule.

## 4. Construction — frozen, no parameter search

1. `monthly_return[t] = gold_close[t] - gold_close[t-1]` (month-end resampled, bid-close-based).
2. **Seasonal months** (fixed set, the practitioner claim as commonly stated): September, October, November, January, February. **Other months**: March–August, December.
3. Sample period: **2003-05 → 2018-12** (full development block — a calendar/seasonal mechanism, not liquidity-sensitive at minute resolution, same "monthly-or-coarser → full range" rule as H3/H5/H6/H9's monthly-cadence siblings).

## 5. Statistical test and decision rule

**Gate 1 (primary, decision-determining)**: `block_bootstrap_difference(seasonal_month_returns, other_month_returns, block_size_a=3, block_size_b=3, n_bootstrap=2000, seed=0)` — decision requires **both** p<0.05 **and** the difference being **positive** (matching the predicted elevated-seasonal-demand direction). A significant negative result is FALSIFIED — wrong-signed.

**Secondary (reported, non-gating)**: the same test run separately on 2003–2010 and 2011–2018 — reported in full regardless of the primary result, never substituted for it.

**No Gate 2 cost-net check** — at monthly cadence, spread cost is immaterial relative to typical monthly gold moves (consistent with how H3/H5/H6/H9 treated cost at this cadence); the decisive question for this hypothesis is whether the statistical claim survives at all, given the staleness caution.

- **Gate 1 fails (either not significant, or wrong-signed) → FALSIFIED.**
- **Gate 1 passes → SUPPORTED** — reported alongside the secondary split-sample check for honest context on stability.

## 6. Variant-budget logging

`hypothesis_id="XAU_H13_seasonal_demand"`, phase 5, trial 13 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

A lunar-calendar-adjusted version of this claim, a different fixed-month set, or treating the split-sample check as decision-determining would each be a new, separately-logged variant.
