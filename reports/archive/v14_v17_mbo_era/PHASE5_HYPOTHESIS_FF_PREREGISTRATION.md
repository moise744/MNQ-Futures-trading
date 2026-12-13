# Phase 5 — Hypothesis FF: Mechanism Development + Pre-Registration
## MNQ Quarterly Contract-Roll Price-Pressure Reversal

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** Fourth
new MNQ hypothesis under the v17.4-raised 75-trial budget, the first built under RESEARCH_RULES.md v17.5's formalized
primary-source discovery discipline (0.15) — sourced directly from CME's own published contract-roll/expiration
mechanics, a primary source, not a secondary idea-generator.

## 0. Why this candidate, and why it is not a near-duplicate of anything already closed

Checked explicitly against the existing record. The one directly adjacent prior result,
`CALENDAR_SPREAD_EVIDENCE_GATHERING.md`, tested the front/back **calendar-spread's own level and 5-day change**
(a continuous, daily-sampled basis/carry measure, reflecting the market's continuously-arbitraged pricing of
financing cost) as a predictor of forward returns — clean null, wrong/unstable sign across years. **This
candidate is a structurally different question**: not "does the spread's *level* predict direction" (an
arbitrage-pricing question, efficiently priced away by design in a liquid financial future) but "does the
**roll event itself** — a discrete, CME-calendar-driven mechanical fact, not a continuously-priced quantity —
create a measurable, temporary price-pressure footprint from concentrated one-directional systematic-fund
rebalancing flow, which then reverts." This is a market-impact/liquidity-provision question, not an
arbitrage-pricing question, and uses an entirely different construction (event-conditioned on the objectively-
determined roll date, not a continuous daily regression on the spread).

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

MNQ (and its underlying NQ) rolls quarterly on CME's standard IMM cycle (Mar/Jun/Sep/Dec), with a well-known,
CME-published expiration schedule. Ahead of each roll, systematic/rules-based participants — trend-following
CTAs, index-tracking and futures-replication products — must migrate continuing exposure from the expiring
front-month contract to the next one, following widely-used, roughly-synchronized roll conventions
(concentrating this flow in a narrow window around the actual contract-volume handover, rather than spreading
it evenly across the quarter). Because most large systematic positions in a given instrument tend to be
one-directionally biased at any given time (net long or net short as a group, not perfectly balanced), this
concentrated roll flow is itself temporarily one-directional — a liquidity-consuming, largely non-informational
order-flow shock, not new information about fundamental value. Standard market-impact theory (temporary price
impact from a large uninformed flow shock reverts once the shock passes and normal two-sided liquidity
resumes — the same broad family of mechanism that classic index-reconstitution and expiration-related studies
document) predicts the roll date's own price move should partially reverse over the following sessions.
**Named loser**: participants who read the roll-window price move as organic directional information and
extend it, rather than recognizing it as a temporary, mechanically-timed, flow-driven distortion.

## 2. Timeframe justification (RESEARCH_RULES.md 0.16 compatibility check)

- **Event/signal timeframe: the single trading day CME's own front-month volume-crossover schedule identifies
  as the roll date** — the same, already-validated, non-lookahead schedule this project's own roll-adjustment
  machinery already uses (`engine/features/roll_adjustment.py`, `engine/instruments.py`'s volume-rollover
  convention, industry-standard, not a fresh invention for this hypothesis).
- **Target/reaction timeframe: 5 trading days forward**, matching this project's own established convention
  (H_S, H_CC) for direct comparability — not a fresh, untested number.
- Genuinely primary-source-grounded (0.15): the event definition traces directly to CME's own published
  contract specifications and this project's own already-validated volume-rollover schedule, not a
  secondary/idea source.

## 3. Construction (frozen)

- **Corpus**: MNQ 1-minute continuous front-month, 2020-2023 development block, loaded with **`roll_adjust=False`**
  (raw, unadjusted prices) — deliberately, since back-adjustment (the default) mechanically removes the exact
  price jump at each roll date this hypothesis needs to observe (this project's own established lesson,
  `feedback_roll_adjust_for_absolute_levels.md` — pass `roll_adjust=False` whenever the analysis needs the real
  price behavior at a roll transition, not a smoothed series).
- **Roll dates**: `engine.corpus._load_schedule()` + `engine.features.roll_adjustment.compute_roll_gaps()` —
  the same, already-validated, non-lookahead volume-crossover schedule already used for this project's own
  roll-adjustment (0.11 — reuse existing infrastructure, not a fresh roll-date derivation).
- **Signal**: `sign(close[roll_date] − close[roll_date − 1 trading day])`, on the raw front-month series — the
  single simplest possible measurement of the roll date's own realized price move, deliberately not a wider or
  tuned window (RESEARCH_RULES.md 0.7's threshold-artifact-risk concern — fewer free parameters, not more).
- **Target**: 5-trading-day-forward return from the roll date's own close (raw series).
- **Direction-aligned test statistic**: `aligned = −sign(roll_day_return) × fwd_ret_5d` — positive if the
  roll-day move partially reverses over the following 5 days, matching this project's established
  "aligned-return" convention (H_DD, H_EE).
- **Significance test**: `block_bootstrap_mean`, block_size=1, n_bootstrap=5000, seed=0 — identical tool used
  throughout this project's MNQ track.
- **Materiality floor**: 2.0 MNQ points (H_S's established convention, reused for consistency). **Alpha**: 0.05.

**Honest, disclosed power limitation, stated upfront rather than discovered after the fact**: MNQ rolls only
4 times per year, giving an expected sample of **n≈14-16** events across the 2020-2023 development block —
smaller than every other MNQ event-conditioned hypothesis tested this cycle (H_F/H_V/H_W/H_Z all had n=31-48,
since FOMC/NFP/CPI/8-Ks recur far more often than a quarterly roll). This is not a reason to decline testing a
genuine, primary-source-grounded, mechanically-real event (RESEARCH_RULES.md 0.1/0.17 — a mechanism's own natural event
frequency, like its stop distance, is not evidence about whether it is real) — but it is a real, stated prior:
even a genuinely present, moderate effect may not reach significance at this sample size, and this must be
interpreted honestly (directionally suggestive vs. decisively confirmed) rather than either oversold or used to
avoid testing a well-motivated primary-source mechanism.

## 4. Decision rule (frozen)

**SUPPORTED** if `p < 0.05` AND `point_estimate > 0` AND `point_estimate > 2.0`. **NOT SUPPORTED** otherwise.
No window, horizon, or threshold will be altered after results are seen.

## 5. Variant budget

Fourth trial under the v17.4-raised 75-trial ceiling (55/75 used before this trial, 20 remaining). Logged as
`hypothesis_id="H_FF_quarterly_roll_pressure_reversal"`, phase 5, once results are computed.
