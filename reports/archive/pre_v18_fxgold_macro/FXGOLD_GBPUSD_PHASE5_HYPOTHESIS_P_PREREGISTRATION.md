# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis P Pre-Registration: CFTC Positioning Flow (Trend-Confirmation)

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 16 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the third and final leg of the CFTC positioning FLOW replication

USD/JPY Hypothesis V and EUR/USD Hypothesis P both tested the CFTC positioning FLOW transformation
(week-over-week first difference in net leveraged-fund positioning, a trend-confirmation/momentum channel,
seeds #91/#157) — both NOT SUPPORTED, both correctly signed but weak throughout. **GBP/USD has never been
tested for this transformation** — its own "D" slot was used for the LEVEL/extremity transformation (already
NOT SUPPORTED, the strongest validation-block near-miss of the 3-pair level replication). This hypothesis
completes the flow-family replication across all three pairs, the natural next step named explicitly in
EUR/USD Hypothesis P's own results.

**Genuinely distinct statistical object from GBP/USD Hypothesis D**: D tested the *level* of positioning (a
52-week rolling z-score of the raw net position) as a contrarian predictor. This hypothesis tests the *first
difference* (flow) — a different transformation of the identical underlying CFTC data — as a trend-CONFIRMING
predictor. Mirrors USD/JPY-V and EUR/USD-P's own construction and mechanism exactly, reasoned fresh for
GBP/USD's own quoting convention (RESEARCH_RULES.md 0.12).

**Mechanism**: when leveraged funds are actively increasing their own net GBP positioning week over week
(rather than merely holding an already-extreme level), this reflects fresh, ongoing conviction — new money
entering the trade — predicting the underlying GBP/USD trend continues in the same direction over the
following week. Same seed sources as USD/JPY-V and EUR/USD-P: Kathy Lien seed #157 (Nick Syiek — positioning
data reads as "concurrent/trend-confirming under normal conditions," contrarian only at genuine extremes) and
seed #91 ("pyramiding into independently-reconfirmed continuity").

**Named participant**: as with USD/JPY-V and EUR/USD-P, a trend-confirmation/momentum claim about who is
*currently adding* to a position, not a "name the forced unwind" contrarian framing — an explicit, disclosed
departure from the usual name-the-loser standard, consistent with how the prior two legs of this family were
already handled.

**Sign, stated in advance**: **negative** — matching GBP/USD Hypothesis D's own sign (no additional flip
between the level and flow transformations for the same pair, exactly mirroring how USD/JPY-V kept USD/JPY-G's
own sign and EUR/USD-P kept EUR/USD-D's own sign — the only flip in this whole family is the one already
established between pairs due to quoting convention, not between level and flow within a pair). GBP/USD, like
EUR/USD, is quoted USD-per-GBP, the inverse convention from USD/JPY's own JPY-per-USD.

## 2. Construction — frozen, identical to USD/JPY-V and EUR/USD-P except the FX pair

**Data**: `data/cftc_cot/gbpusd_tff_weekly.csv`, already owned, no new data. **Predictor**:
`delta[t] = net_lev_position[t] − net_lev_position[t-1]` (week-over-week first difference), standardized via a
52-week rolling z-score of the delta series itself. `PUBLISH_LAG_DAYS=3`, `FORWARD_WINDOW_DAYS=7`.
**Statistical tool**: `block_bootstrap_correlation`, `block_size=4`.

## 3. Sample period and split — identical to USD/JPY-V, EUR/USD-P, and GBP/USD-D (0.19 consistency)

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

`hypothesis_id="FXGOLD_GBPUSD_P_cot_positioning_flow"`, phase 5, trial 16 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that GBP/USD's own result will match USD/JPY-V's or EUR/USD-P's own (both
already NOT SUPPORTED, correctly-signed-but-weak) — each pair's own result stands on its own evidence per
RESEARCH_RULES.md 0.12. Given the already-observed 3-way heterogeneity in the LEVEL transformation of this same data
(Hypotheses G/D/D — no two pairs shared the same result shape) contrasted with the FLOW transformation's own
first two legs both landing in the same weak-uninformative bucket, no assumption is made about whether GBP/USD
will extend the flow family's own emerging uniformity or break it — this is exactly the open question this
hypothesis is designed to answer.
