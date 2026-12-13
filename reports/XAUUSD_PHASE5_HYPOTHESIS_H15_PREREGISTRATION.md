# XAU/USD Phase 5 — Hypothesis H15 Pre-Registration: FOMC Initial-Reaction Continuation vs. Reversal

**Track:** XAU/USD. **Phase:** 5 (a new hypothesis in the FOMC mechanism family established by H11/H12, not a Phase 6 conditioning of either — it tests a new claim, not a regime-split of an already-validated one). **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Why this hypothesis, and why now

H11 (falsified: no significant mean drift across a broad 13:00–16:00 ET window) and H12 (supported, descriptive only: realized volatility genuinely compresses before and expands after the ~14:00–14:15 ET release) together establish that **something real and volatile happens right at the FOMC release**, even though H11 found no net directional drift across the full afternoon. The natural next question neither H11 nor H12 asked: **within** that burst of post-announcement volatility, does the *initial* reaction continue (as slower participants catch up to the new information) or partially reverse (as an initial knee-jerk/algorithmic overreaction gets corrected once the full statement and any press conference are digested)? This is a genuinely new claim, not a re-test of H11 (which looked at net drift over a much broader window) or H12 (which looked at volatility magnitude, not direction-conditional-on-direction). No new data acquisition — reuses the FOMC calendar already built for H11/H12.

## 2. Mechanism, named loser, and sign — two-sided by design (0.7's confirmation-bias check)

Two competing, genuinely plausible stories, neither assumed in advance:

- **(a) Continuation**: the initial post-release move reflects real repricing that slower participants (those still reading/parsing the full statement, or waiting for the press conference) extend as they catch up. **Named loser**: participants who fade the initial move too early.
- **(b) Reversal**: the initial move is disproportionately an algorithmic/knee-jerk overreaction to the headline statement, which partially corrects once more careful analysis (and, in later years, the press conference) is digested. **Named loser**: participants who chase the initial knee-jerk move.

## 3. Construction — frozen, no parameter search

1. **Initial window**: `14:00–14:15 America/New_York`, on each of the 88 FOMC dates — brackets the historical primary release time (H12's own pre-registration cited this same ~14:00–14:15 ET window). `initial_move = close(14:15) - close(14:00)`.
2. **Continuation window**: `14:15–15:00 America/New_York`, same days. `continuation_move = close(15:00) - close(14:15)`.
3. Both bid-close-based, same construction as H11/H12.

## 4. Sample period

**2008-01-01 → 2018-12-31**, the same 88 FOMC dates as H11/H12.

## 5. Statistical test and decision rule — two-sided (Section 2's honest framing)

**Gate 1**: `block_bootstrap_correlation(initial_move, continuation_move)` across the 88 FOMC days, block_size=3, n_bootstrap=2000, seed=0, two-sided, H0: r=0. No sign predicted in advance — reported in full whichever way it comes out.

**Gate 2** (only if Gate 1 passes): implied rule `trade_side = sign(correlation) * sign(initial_move)`, applied to `continuation_move`. Mean tested against mean worst-case round-trip spread cost (14:15 and 15:00 ET bars' own spreads, same worst-case inflation as prior hypotheses).

- **Gate 1 p ≥ 0.05 → FALSIFIED.**
- **Gate 1 p < 0.05, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 p < 0.05, Gate 2 mean > cost → Category C.**

**A structural caveat, stated in advance**: n=88 is a hard ceiling (the Fed meets 8x/year, same constraint H11 hit) — a null here would be genuinely uninformative about small effects, not strong evidence of "no relationship," and this is disclosed here rather than only if it becomes convenient after seeing a null result.

## 6. Variant-budget logging

`hypothesis_id="XAU_H15_fomc_initial_reaction_continuation"`, phase 5, trial 15 of the declared 50.

## 7. What would make this a new hypothesis rather than a variant (0.19)

Different window widths, or extending the continuation window further into the session, would each be a new, separately-logged variant.
