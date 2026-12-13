# XAU/USD Phase 5 — Hypothesis H22 Pre-Registration: Round-Number Psychological Level Reaction

**Track:** XAU/USD. **Phase:** 5 — a genuinely new mechanism family for this session (behavioral/psychological, not macro, session, momentum, or calendar — none of H1–H21 tested this), motivated by real precedent, not manufactured to fill the trial budget. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Why this candidate, and why now — a real precedent, a fresh instrument, not a reopening

The MNQ track independently found a real "magnet" effect at round-number price levels — a genuine, statistically real phenomenon that nonetheless failed every cost tier tested there (per this project's own memory/prior reports). Two things make this a legitimate, non-manufactured candidate for XAU/USD rather than a recycled idea: **(1)** per RESEARCH_RULES.md §1's explicit non-transfer rule, an MNQ finding is never inherited evidence for XAU/USD — this must be tested fresh, and 0.22 confirms a new instrument is not a "reopening" requiring special justification, it is definitionally a new hypothesis. **(2)** Round-number psychological anchoring is, if anything, a *more* plausible mechanism for gold specifically than for an equity-index future: gold is quoted and discussed in financial media overwhelmingly in round hundred-dollar terms ("$2,000 gold," "$1,800 support," "$4,000 gold" in 2025's rally) in a way MNQ's own index level rarely is — a genuinely different, instrument-specific reason to expect the effect might behave differently here, not just a copy of the MNQ test.

## 2. Mechanism, named loser, and sign — two-sided by design (0.7)

Round price levels (here: multiples of $100) plausibly attract clustered order flow — stop-losses, profit targets, and algorithmic/retail entry orders anchored to psychologically salient round numbers — creating either **(a) rejection/reversal** (the level acts as support/resistance, with two-sided liquidity concentrated there causing price to bounce) or **(b) magnet/breakthrough** (once touched, the level's order cluster gets absorbed and price accelerates through, consistent with a "stop-hunt" story). **Named loser**: participants whose stops or orders cluster predictably at round levels, providing liquidity that either defends the level (rejection story) or gets run through it (breakthrough story) — a standard, specific market-microstructure loser story, not a vague "trend-fighters" claim. **This test does not presuppose which**, matching the same honest, sign-agnostic treatment already used for H2, H5, H9, H21.

## 3. Construction — frozen, no parameter search

1. **Round levels**: multiples of $100 (chosen specifically because gold is discussed in financial media at this granularity — not an arbitrary fine grid; a $10 grid was considered and rejected because its "roundness" would mean something different at $340/oz (2003) than at $4,300/oz (2025), a scale-consistency problem $100 avoids by staying a plausible headline-level figure across the whole sample).
2. **Touch event**: the first 1-minute bar whose high or low comes within $0.50 of a round $100 level, **after** price was previously at least $5.00 away from that same level (avoiding re-triggering repeatedly while price hovers near a level — the same bet-independence discipline already applied in H1/H4).
3. **Approach side**: `approaching_side = +1` if price was below the level and rising into it, `-1` if above and falling into it.
4. **Signed reversal return**: `signed_reversal_return = -approaching_side * (close[touch + h] - close[touch])` — positive values indicate rejection/reversal (price moved back away from the level), negative values indicate magnet/breakthrough (price continued through).

## 4. Horizons

**Primary**: 15 minutes. **Secondary/context** (reported, never substituted for the primary): 5, 30, 60 minutes.

## 5. Sample period

**2008-01-01 → 2018-12-31** — a minute-resolution, liquidity-sensitive construction, same restriction as H1/H4/H17/H18.

## 6. Statistical test and decision rule — two-sided, sign not presupposed

**Gate 1**: `block_bootstrap_mean(signed_reversal_return at h=15, block_size=5, n_bootstrap=2000, seed=0)` vs. null=0, two-sided. No sign predicted in advance — reported honestly whichever way it comes out (per Section 2).

**Gate 2** (only if Gate 1 passes): mean signed_reversal_return vs. mean worst-case round-trip spread cost (touch-bar and exit-bar spreads, same worst-case inflation as prior hypotheses).

- **Gate 1 p ≥ 0.05 → FALSIFIED.**
- **Gate 1 p < 0.05, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 p < 0.05, Gate 2 mean > cost → Category C.**

## 7. Variant-budget logging

`hypothesis_id="XAU_H22_round_number_reaction"`, phase 5, trial 22 of the declared 50. **Return series will be logged as the properly signed strategy return** (`signed_reversal_return`, not a raw underlying price series), per the standing methodology requirement added after the DSR analysis (`reports/XAUUSD_PHASE5_DSR_MULTIPLE_TESTING_ANALYSIS.md` §6).

## 8. What would make this a new hypothesis rather than a variant (0.19)

A different round-level granularity ($50, $25), a different touch-proximity threshold, or a different horizon would each be a new, separately-logged variant.
