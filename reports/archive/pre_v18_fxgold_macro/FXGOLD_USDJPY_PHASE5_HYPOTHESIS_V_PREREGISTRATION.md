# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis V Pre-Registration: CFTC Positioning Flow (Trend-Confirmation)

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 22 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new COT construction: positioning FLOW, not LEVEL

Hypotheses G and H (both NOT SUPPORTED) tested whether the *level* of CFTC leveraged-fund net positioning
(a 52-week rolling z-score) predicts a *contrarian* reversal — crowded positioning unwinding. **This hypothesis
tests a structurally different claim: whether the week-over-week *change* (flow) in net leveraged
positioning predicts *trend-confirming* continuation**, not reversal — directly motivated by Kathy Lien seed
#157 (`FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` line 3878, Nick Syiek: sentiment/positioning data should
be read as "concurrent/trend-confirming under normal conditions," flipping to contrarian only at genuine
extremes — an explicit refinement of this track's own already-tested always-contrarian framing) and seed #91
(line 3615: "pyramiding into independently-reconfirmed continuity" — scaling into a position specifically
because a setup keeps reconfirming, a technique premised on continued positioning in one direction being
informative about continuation, not imminent reversal).

**Genuinely distinct statistical object from Hypotheses G/H**: those tested the *level* of positioning
(standardized against its own 52-week history) as a contrarian predictor. This hypothesis tests the *first
difference* (flow) as a trend-confirming predictor — a different transformation of the identical underlying
CFTC data, testing a different, non-extremity-conditioned mechanism (ordinary week-to-week positioning changes,
not crowded-extreme unwinding).

**Mechanism**: when leveraged funds are actively increasing their own net long positioning week over week
(rather than merely holding an already-extreme level), this reflects fresh, ongoing conviction — new money
entering the trade, not an already-stretched position vulnerable to unwinding — predicting the underlying
price trend continues in the same direction, at least over the following week.

**Named participant**: not a specific counterparty being harmed — a trend-confirmation/momentum claim about
who is *currently adding* to a position, distinct from Hypotheses G/H's own "name the forced unwind" contrarian
framing (an explicit, disclosed departure from the usual name-the-loser standard, consistent with how this
track's own calendar hypotheses were already handled).

**Sign, stated in advance**: **positive** — the week-over-week change (flow) in net leveraged-fund positioning
is positively correlated with USD/JPY's own forward 1-week return.

## 2. Construction — frozen, reuses the already-owned CFTC COT data, a new transformation

Identical data source and forward-return construction to Hypotheses G/H
(`data/cftc_cot/usdjpy_tff_weekly.csv`, `PUBLISH_LAG_DAYS=3`, `FORWARD_WINDOW_DAYS=7`). **New predictor**:
`delta[t] = net_lev_position[t] − net_lev_position[t-1]` (the week-over-week first difference), standardized
via a 52-week rolling z-score of the *delta series itself* (not the level series), matching Hypotheses G/H's
own rolling-standardization discipline applied to the new transformation.

**Statistical tool**: `block_bootstrap_correlation` (delta z-score vs. forward 1-week USD/JPY return),
`block_size=4` (matching Hypotheses G/H's own established block size for this weekly-resolution data).

## 3. Sample period and split — identical to Hypotheses G/H (0.19 consistency)

Development block: 2011-01-01 to 2021-12-31 (same CFTC-data-availability-driven start as G/H). Validation
block: 2022-01-01 to 2024-12-31. COT data loaded from 2010-07-01 for the rolling-window burn-in, identical to
G's own convention.

## 4. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_correlation`, α=0.05, one-tailed positive (r > 0). Gate 2 (validation
block): same construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_V_cot_positioning_flow"`, phase 5, trial 22 of the declared 40. Logged via
`engine/fxgold_usdjpy_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim about Hypotheses G's or H's own (already NOT SUPPORTED) level-extremity results —
this is a structurally distinct transformation and mechanism, tested on its own terms (RESEARCH_RULES.md 0.7 — not a
re-specification, since the predictor itself is mathematically different, not merely a sign-flip of the same
variable). No claim this generalizes across pairs — tested fresh on USD/JPY first.
