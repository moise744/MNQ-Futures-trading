# XAU/USD Phase 6 — Hypothesis H14 Pre-Registration: Does the H2 Session-Reversal Effect Concentrate in Large Asian-Session Moves?

**Track:** XAU/USD. **Phase:** 6 (Regime/condition discovery — "when does a validated mechanism actually work," RESEARCH_RULES.md §4) — the first Phase 6 work this track has done, following up on H2 (Phase 5, Category B) rather than testing a fresh Phase 1 candidate. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20). Logged as a new, separate hypothesis (0.19), not a reopening of H2 (0.22) — H2 remains closed exactly as reported; this asks a genuinely new question about it.

## 1. Why this follow-up, and why now

H2 (`reports/XAUUSD_PHASE5_HYPOTHESIS_H2_RESULTS.md`) found a real, statistically significant reversal relationship between Asian-session and next-London-session gold returns (r=−0.075, p=0.005) — but the average implied-rule return (+0.21 points) fell well short of the round-trip cost (1.42 points), landing at Category B, not C. Rather than treat that as the final word, this is a mechanism-grounded, specifically-motivated follow-up: H1 and H4 both tested (with mixed results) the idea that **liquidity-driven overshoots scale with move size** — a large move is more likely to reflect a temporary order-flow imbalance than a small one. H2's own mechanism (Section 2 of its pre-registration) is exactly this same liquidity-artifact story, just applied at the session-return scale rather than the single-bar scale. **The natural, mechanism-consistent question**: does the reversal effect concentrate in — and become economically stronger during — unusually *large* Asian-session moves, where the liquidity-artifact story is most plausible, while being negligible during small, routine moves where it is least plausible?

This is legitimate Phase 6 work (RESEARCH_RULES.md §4: "Regime/condition discovery — when does a validated mechanism actually work"), not an attempt to retroactively rescue H2's Category B classification by searching conditions until one clears cost — the condition tested here (move-size magnitude) is the same mechanism H2 itself already stated, not a new, unmotivated slice chosen after seeing H2's numbers.

## 2. Construction — frozen, reuses H2's own already-defined session-pair data, one new split

1. Reuse the exact same (asian_return, london_return) pairs H2 computed (`scripts/xauusd_phase5_h2_session_relationship.py`'s session-pairing logic, 2008–2018, n=2,869 pairs) — not recomputed differently.
2. **Split by |asian_return| relative to its own sample median** (a clean, round, non-fitted split — not a percentile chosen to maximize a subset's apparent performance): "large-move half" = pairs where `|asian_return|` is at or above the full sample's median absolute value; "small-move half" = below it.
3. **Implied trading rule, reusing H2's own already-established sign** (not re-discovered here): `trade_side = -sign(asian_return)` (H2's Gate 1 found a negative correlation, i.e., reversal — this is not a new parameter, it is H2's own finding, applied here as a given). `realized_return = trade_side * london_return`.

## 3. Statistical test and decision rule

**Gate 1 (primary, decision-determining)**: within the **large-move half only**, `block_bootstrap_mean(realized_return, block_size=5, n_bootstrap=2000, seed=0)` vs. the mean worst-case round-trip spread cost for that subset (same cost construction as H2). This is a **one-sided** test in spirit (the follow-up's whole premise is that the effect should be *stronger*, not merely present, in this subset) — decision requires the mean to be both statistically distinguishable from zero (p<0.05, two-sided test statistic, reported in full) and to exceed the cost.

**Reported for context, non-gating**: the same test on the **small-move half**, to show the contrast the mechanism predicts (small moves should show a weaker or absent effect).

- **Large-move-half mean does not clear both significance (p<0.05) and cost → FALSIFIED** (the effect does not concentrate in large moves the way the mechanism predicted, at least not to a cost-net-tradable degree).
- **Large-move-half mean clears both → CATEGORY C** (an economically tradable, regime-conditioned version of H2's mechanism, restricted explicitly to large Asian-session moves — this specific, narrower claim, not H2's original unconditional one).

## 4. Variant-budget logging

`hypothesis_id="XAU_H14_session_reversal_large_move_conditioning"`, phase 6, trial 14 of the declared 50 — logged as a new hypothesis per 0.19, explicitly cross-referencing H2 as its origin.

## 5. What would make this a further new hypothesis rather than a variant (0.19)

A different split threshold (e.g., top tertile instead of median), conditioning on a different variable (e.g., spread width instead of move size), or extending to other session pairs would each be a further new, separately-logged variant.
