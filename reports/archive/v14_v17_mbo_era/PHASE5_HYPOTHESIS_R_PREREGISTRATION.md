# Phase 5 — Hypothesis R: Mechanism Development + Pre-Registration
## Market Profile Value Area Breakdown Rejection on MNQ

**Status: mechanism developed and stated below; decision rule, parameters, and materiality floor fixed BEFORE
this formal trial is run.** Elevates `MARKET_PROFILE_VALUE_AREA_EVIDENCE_GATHERING.md` — a Discovery-stage
exploratory check on the same 2020-2023 development block — to a genuine, fully-rigorous Phase 5 hypothesis,
following the same precedent this project already established for Hypothesis Q (an informal check on the
development block, followed by a separately frozen, more rigorous formal trial on the same block — the
project's held-out 2024 validation block and 2025 one-shot holdout are reserved for eventual strategy-level
validation, not spent on individual Phase 5 hypotheses; see `PHASE2_SPLIT_DESIGN_AND_VARIANT_BUDGET.md`).

## 0. Why this candidate, honestly, including its own prior Discovery-stage result

The Discovery-stage check (`MARKET_PROFILE_VALUE_AREA_EVIDENCE_GATHERING.md`) found: closing below the prior
session's Market Profile Value Area predicts a forward reversion (bounce-back), significant at both 1-day
(mean +22.84 pts, p=0.012) and 5-day (mean +69.54 pts, p=0.018) horizons, both above the 2.0-point materiality
floor used throughout this project. This is the first candidate this session whose sign held consistently
across all four years (2020-2023) and survived excluding 2020. **One caveat is carried forward honestly, not
dropped**: a check for whether the effect strengthens with breakout magnitude was mixed — it strengthened at
1d (as the mechanism predicts) but reversed at 5d (shallow penetration outperformed deep penetration). This
pre-registration's decision rule (§5) is deliberately designed to be conservative about that exact
inconsistency, not to paper over it.

The complementary `breakout_up` classification showed no effect in Discovery and is **not** part of this
hypothesis — this is a one-sided (downside-breakdown-only) hypothesis, stated as such up front, not silently
narrowed after the fact (the asymmetry was visible in the very first Discovery check, before any further
analysis).

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

**Unconfirmed Value Area breakdown / auction-rejection mechanism**, from CME's own Market Profile framework
(Steidlmayer; exchange-documented, not a retail-educator claim; RESEARCH_RULES.md §0.12 rank 5 — trading-system-
engineering-adjacent reference material, sourced from exchange documentation per §0.15's explicit inclusion of
that source type). A session's Value Area (the price range containing ~70% of that session's traded volume,
built around the Point of Control) represents where genuine two-sided participation agreed on fair value.
Price closing *below* the prior session's Value Area without confirming follow-through participation is a
probe that failed to establish new, lower-value acceptance — the auction's own two-sided price-discovery
process pulls price back toward the range where real transaction agreement already occurred.

**Named loser**: participants who sell (or short) into or below a Value Area low without confirming that
genuine, broad participation — not just a brief, thin-volume price excursion — supports the new level. This is
a well-documented failure mode in discretionary and systematic futures trading practice: chasing a level that
lacks real two-sided volume behind it, only for price to be pulled back by the resumption of trade at the
prior, already-agreed fair-value range. The compensated counterparty is whoever buys the unconfirmed low.

**Distinct from every closed hypothesis in this project**: not a single-average reversion (Hypothesis L, VWAP-
deviation, falsified); not any of the five ICT price-pattern concepts tested this session (FVG, Order Block,
Liquidity Sweep, Market Structure Shift, Judas Swing — all pattern-recognition claims about price shape, not
volume-distribution claims); not a COT/positioning, implied-vol, or cross-asset external-signal candidate (all
nine of which failed this session per `CROSS_ASSET_SIGNAL_FORWARD_PREDICTABILITY_SYNTHESIS_2026-08-07.md`,
none of which used volume-at-price data at all).

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

An auction-rejection mechanism operating on a single prior session's volume distribution naturally resolves
over a short number of subsequent sessions — the "session dynamics" row of RESEARCH_RULES.md 0.16's illustrative table
(minutes to hours, extended here to a small number of days for the auction-correction process to complete).
**This is also why the hypothesis is scoped to 1-day and 5-day horizons only, not 20-day**: the mechanism is
about correcting a specific, recent unconfirmed probe, not a claim about persistent directional drift a month
later — Discovery's own 20-day check showed nothing (p=0.498), consistent with this mechanism-driven horizon
scoping, not a post-hoc exclusion of an inconvenient result. Data: already-owned 1-minute continuous
front-month OHLCV — no new data required.

## 3. Signal definition — fixed before this trial is run

**Data**: `engine.corpus.load_continuous_front_month`, 1-minute front-month continuous, roll-adjusted,
2020-2023 development block only.

**Session definition**: full calendar-day grouping (`date_only`, matching the Discovery script) — MNQ's own
nearly-24-hour trading session, not restricted to the cash-market hours used by some other hypotheses (e.g.
Q). This is a deliberate, disclosed design choice: Market Profile is an exchange-session concept, and MNQ's
own listed session is the relevant unit here, not the underlying cash equity market's shorter session.

**Value Area construction**: for each session, bucket every 1-minute bar's volume into fixed 5.0-point price
buckets keyed on the bar's close price. Point of Control (POC) = the bucket with maximum volume. Value Area:
starting from the POC bucket, repeatedly add whichever adjacent bucket (immediately above or immediately
below the current included range) holds more volume, until cumulative included volume reaches 70% of the
session's total volume. VAH = top of the highest included bucket; VAL = bottom of the lowest included bucket.
(Exact implementation: `scripts/market_profile_value_area_evidence_gathering.py::compute_value_area`, reused
unchanged, not reimplemented, per RESEARCH_RULES.md §0.11.)

**Signal**: on trading day *t*, let VAL(*t*-1) be the immediately prior session's Value Area Low. If
close(*t*) < VAL(*t*-1), the day is classified `breakout_down` and enters the sample. (`breakout_up` and
`inside_value` days are excluded from this hypothesis's decision rule per §0.)

**Trade specification**: LONG entry at close(*t*) (the classifying bar's close — the same point Discovery
measured forward returns from). Two arms, evaluated jointly:
- **1-day arm**: exit at close(*t*+1).
- **5-day arm**: exit at close(*t*+5).

Return in points, no leverage/contract-count assumptions beyond the project's standard 1-contract convention.

## 4. Baseline and significance testing

Each arm tested against a null of zero mean return via `block_bootstrap_mean` (block size = the arm's own
horizon — 1 for the 1-day arm, 5 for the 5-day arm, matching this project's established convention of blocking
by horizon to account for return-overlap autocorrelation). 5,000 bootstrap resamples, seed=0, two-sided,
α=0.05. Each arm's mean is also compared against the unconditional (unconditioned-on-classification) baseline
mean forward return at the same horizon, reported descriptively (as in Discovery), though the primary decision
rule (§5) tests against zero, not against the baseline, for a cleaner, more conservative bar.

## 5. Decision rule, fixed in advance

**H_R (Value Area breakdown rejection) is supported only if BOTH conditions hold jointly** — a deliberately
more conservative structure than requiring only one horizon, chosen specifically because Discovery's own
penetration-magnitude check showed inconsistency between the 1d and 5d horizons (§0):

1. The 1-day arm's mean return is statistically significant (α=0.05, positive) **and** exceeds the 2.0 MNQ
   point materiality floor used throughout every Phase 5 hypothesis.
2. The 5-day arm's mean return is statistically significant (α=0.05, positive) **and** exceeds the 2.0 MNQ
   point materiality floor.

**Not supported** if either condition fails on its own — a result significant at only one horizon is treated
as **not supported**, consistent with the caution this project has applied to every other horizon-inconsistent
finding this session (VRP, DXY), even though this candidate's underlying mechanism (§1-2) is more clearly
scoped than those external-signal candidates were.

## 6. Regime reporting, fixed in advance (RESEARCH_RULES.md §0.8, directly responsive to Discovery's own flagged pattern)

Report both arms **separately for each year 2020-2023**, and **separately excluding 2020** (the COVID-crash
year), exactly as Discovery already began — this pre-registration commits to running it as part of the formal
decision, not as an after-the-fact caveat. Full-sample (2020-2023) remains the primary decision-rule
evaluation (§5); the regime breakdown is reported alongside it descriptively, per this project's standing
multi-regime disclosure requirement, not as an alternative decision path or a chance to select a favorable
sub-period.

## 7. What would NOT count as a fair test

- Adjusting the bucket size (5.0 points), the Value Area percentage (70%), the session definition, the
  materiality floor, or either horizon after seeing this trial's results.
- Treating a single-horizon significant result (1d only, or 5d only) as sufficient — §5 requires both.
- Substituting the 20-day horizon if 1d/5d fails to clear the bar — 20-day was already checked in Discovery
  (null) and is explicitly out of scope for this hypothesis (§2).
- Discarding any year from the regime breakdown after seeing an unfavorable result.
- Using 2024 or 2025 data — 2020-2023 development block only, per this project's holdout discipline.
- Extending this hypothesis's conclusion to the `breakout_up` classification, which is explicitly out of
  scope (§0).

## 8. Variant budget

1 trial (both arms evaluated jointly as a single pre-registered hypothesis, consistent with how Hypothesis Q
logged its two-arm overnight/intraday comparison as one trial). Logged via `engine.variant_budget.log_trial`,
bringing the cumulative count to **43/45** of the declared Phase 5-9 budget once run — a planning discipline,
not a hard technical stop (`PHASE2_SPLIT_DESIGN_AND_VARIANT_BUDGET.md` §3), but close enough to the declared
ceiling to note plainly rather than leave unstated.
