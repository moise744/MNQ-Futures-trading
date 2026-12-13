# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis P Pre-Registration: CFTC Positioning Flow (Trend-Confirmation)

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 16 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — closing a third genuine gap: EUR/USD and GBP/USD were never tested for CFTC positioning FLOW (only USD/JPY was)

A direct audit of every pair's own tested-hypothesis list (the same technique that surfaced the EUR/USD oil
gap and the GBP/USD 2-year-yield gap, both closed in the two immediately preceding rounds) finds a third gap:
**USD/JPY Hypothesis V tested CFTC positioning FLOW (the week-over-week first difference of net leveraged-fund
positioning, a trend-confirmation/momentum channel) — EUR/USD and GBP/USD have only ever been tested for the
LEVEL/extremity transformation of this same data (Hypotheses D on both pairs, both NOT SUPPORTED, contrarian
framing).** This hypothesis closes the gap for EUR/USD; a matching GBP/USD hypothesis is named as the natural
next step to complete this replication (not performed this round, per this track's own one-hypothesis-per-round
discipline).

**Genuinely distinct statistical object from EUR/USD Hypothesis D**: D tested the *level* of positioning
(a 52-week rolling z-score of the raw net position) as a contrarian predictor — extreme crowded positioning
predicting reversal. This hypothesis tests the *first difference* (flow) — a different transformation of the
identical underlying CFTC data — as a trend-CONFIRMING predictor: ordinary week-to-week increases in net
positioning reflecting fresh conviction, not an already-stretched extreme vulnerable to unwinding. Mirrors
USD/JPY Hypothesis V's own construction and mechanism exactly, reasoned fresh for EUR/USD's own quoting
convention (RESEARCH_RULES.md 0.12).

**Mechanism**: when leveraged funds are actively increasing their own net EUR positioning week over week
(rather than merely holding an already-extreme level), this reflects fresh, ongoing conviction — new money
entering the trade — predicting the underlying EUR/USD trend continues in the same direction over the
following week. Same seed sources as USD/JPY-V: Kathy Lien seed #157 (Nick Syiek — positioning data reads as
"concurrent/trend-confirming under normal conditions," contrarian only at genuine extremes) and seed #91
("pyramiding into independently-reconfirmed continuity").

**Named participant**: as with USD/JPY-V, this is a trend-confirmation/momentum claim about who is *currently
adding* to a position, not a "name the forced unwind" contrarian framing — an explicit, disclosed departure
from the usual name-the-loser standard, consistent with how USD/JPY-V was already handled.

**Sign, stated in advance**: **negative** — matching EUR/USD Hypothesis D's own sign (no additional flip
between the level and flow transformations for the same pair, exactly mirroring how USD/JPY Hypothesis V kept
the identical sign as USD/JPY Hypothesis G — the only flip in this whole family is the one already established
between pairs, due to quoting convention, not between level and flow within a pair).

## 2. Construction — frozen, identical to USD/JPY-V except the FX pair

**Data**: `data/cftc_cot/eurusd_tff_weekly.csv`, already owned, no new data. **Predictor**:
`delta[t] = net_lev_position[t] − net_lev_position[t-1]` (week-over-week first difference), standardized via a
52-week rolling z-score of the delta series itself. `PUBLISH_LAG_DAYS=3`, `FORWARD_WINDOW_DAYS=7`.
**Statistical tool**: `block_bootstrap_correlation`, `block_size=4`.

## 3. Sample period and split — identical to USD/JPY-V and EUR/USD-D (0.19 consistency)

Development block: 2011-01-01 to 2021-12-31 (CFTC-data-availability-driven start, same as D). Validation block:
2022-01-01 to 2024-12-31. COT data loaded from 2010-07-01 for the rolling-window burn-in.

## 4. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_correlation`, α=0.05, one-tailed negative (r < 0). Gate 2 (validation
block): same construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_P_cot_positioning_flow"`, phase 5, trial 16 of the declared 40. Logged via
`engine/fxgold_eurusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that EUR/USD's own result will match USD/JPY-V's own (NOT SUPPORTED, weak both
directions) — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12. Given the already-observed
3-way heterogeneity in the LEVEL transformation of this same data (Hypotheses G/D/D — no two pairs shared the
same result shape), no assumption is made about whether the FLOW transformation will show similar
heterogeneity or a more consistent pattern.
