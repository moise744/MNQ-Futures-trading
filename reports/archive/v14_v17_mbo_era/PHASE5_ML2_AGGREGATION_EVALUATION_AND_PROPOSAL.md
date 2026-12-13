# Evaluation: Did Daily Aggregation Hide Information ML1 Needed? A Tiered Proposal, Not a Default "Yes"

**STATUS UPDATE (2026-08-03): Tier 1 was approved by the owner and executed as Hypothesis ML2. Result:
NOT SUPPORTED (falsified), same disposition as ML1, but with a materially larger point estimate and higher
MDA feature importance — confirming the measurement-quality concern this document raises was real, but not
sufficient to change ML1's conclusion. Full results: `reports/PHASE5_HYPOTHESIS_ML2_RESULTS.md`,
`reports/PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §22. Tier 2 (full intraday redesign) remains un-executed
and, per this document's own §5 recommendation, is not the next default step. The evaluation and proposal
below are preserved unedited as the record of reasoning that led to that decision.**

**Requested by the owner**: evaluate specifically whether timeframe aggregation could have hidden conditional
intraday effects that daily data could not capture, and present the appropriate next decision point per
RESEARCH_RULES.md's governance framework — not assume a new attempt is automatically warranted. This document answers
that question, distinguishes it from the broader "should the mechanism itself be tested at intraday scale"
question already addressed in `reports/PHASE5_ML1_TIMEFRAME_EVALUATION.md`, and presents a scoped, tiered
option for owner decision. **Nothing here is executed or approved — this is the proposal, not the trial.**

## 1. Two genuinely different questions, not one — separated deliberately

`PHASE5_ML1_TIMEFRAME_EVALUATION.md` already addressed: *should the regime-conditioning mechanism itself
operate at intraday scale* (minutes-to-hours labeling, intraday trend/momentum) — and found the case weaker
than Hypothesis G's precedent, because regime-conditioning doesn't share G's inherent, theoretical tie to
minutes-scale resolution.

**This is a different, narrower, more precisely answerable question**: *did aggregating 1-minute bars into
daily bars destroy information that ML1's own features needed, independent of whether the labeling/prediction
target itself should change?* These can have different answers — a daily-scale mechanism can still be
measured with feature *inputs* derived from finer-resolution data without changing what's being predicted or
over what horizon.

## 2. Concrete, specific evidence this project already has — not a general "intraday might help" hand-wave

**Volatility**: ML1's `vol_20d`/`vol_60d` features used close-to-close daily log returns. This is a
well-established, quantifiable information loss in the volatility-estimation literature (Andersen &
Bollerslev-style realized variance): a day with large intraday swings that closes near its open shows *low*
close-to-close volatility despite genuinely high realized activity — the daily return simply cannot see what
happened between the open and close. This project owns the exact 1-minute data needed to compute a genuine
realized-volatility estimate (sum of squared 1-minute log returns within a session) and did not use it in
ML1.

**Liquidity**: ML1's `liquidity_cs_spread` feature used Corwin-Schultz on daily bars — and this project's
*own* Phase 2 audit already found this specific measurement implausible at daily resolution (median implied
spread ~16.5 points / ~65 ticks, unrealistic for an instrument that trades near a 1-tick spread most of the
time — `reports/PHASE2_FFD_CORWINSCHULTZ_REGIME.md` §2). ML1 used a feature this project had *already
documented as a poor daily-resolution proxy*, without revisiting that known limitation when designing ML1.

**This is concrete, not speculative**: two specific features had known or well-established reasons to be
poorly measured at daily resolution, independent of any assumption that "intraday is better."

## 3. Why ML1, as executed, cannot distinguish "no effect" from "poorly-measured effect" for these two features

ML1's MDA/SFI results showed `vol_20d`, `vol_60d`, and `liquidity_cs_spread` among the weakest, least
informative features (§4 of `PHASE5_HYPOTHESIS_ML1_RESULTS.md`). Two explanations are equally consistent with
that finding: (a) volatility/liquidity regime genuinely carries no information for this mechanism, or (b) the
specific way they were measured (close-to-close daily std; 2-bar daily Corwin-Schultz) was too noisy or
already-known-implausible to detect a real relationship a better estimate would reveal. **ML1 cannot
distinguish these on its own — its features were never given a fair, well-measured test.**

## 4. Tiered proposal — Tier 1 is well-justified and scoped; Tier 2 is not recommended as a next step

**Tier 1 (proposed): replace only the two poorly-measured features with intraday-derived equivalents,
changing nothing else.** Keep the daily-scale triple-barrier labeling, the 10-trading-day holding period, the
trend/calendar/price-location features, the model class, the CV design, and the decision rule *exactly* as
ML1 had them. Replace:
- `vol_20d`/`vol_60d` → rolling 20-day/60-day realized volatility (sum of squared 1-minute log returns per
  session, then rolled), computed from the already-owned 1-minute corpus.
- `liquidity_cs_spread` → an intraday-derived liquidity/activity proxy (e.g., session-aggregated 1-minute
  realized range or volume-based measure), replacing the daily-resolution Corwin-Schultz estimator this
  project already knows is implausible at that resolution.

This is a **narrow, surgical, well-isolated test** of exactly the concern raised: does better-measured
volatility/liquidity information change the result, holding everything else fixed? A negative result here
would be genuinely informative (ruling out "crude measurement" as the explanation, strengthening ML1's
original conclusion); a positive result would be a real, new finding this project hasn't seen before.
**Materially different dataset** (uses 1-minute data to construct features, not just daily OHLC — RESEARCH_RULES.md
§0.3), satisfying a reopening condition on its own terms, not a retry of ML1 hoping for a different draw.

**Tier 2 (evaluated, not recommended as the next step): full intraday redesign** — new labeling scale,
intraday trend/momentum, minutes-to-hours holding periods. This remains the larger, more speculative
undertaking already evaluated in `PHASE5_ML1_TIMEFRAME_EVALUATION.md` §3-4, where the mechanism-level
justification was found weaker than Hypothesis G's own precedent. Not proposed here as the next action;
listed for completeness since the owner's question could be read to include it.

## 5. Costs and risks, stated honestly

- New, modest infrastructure: a session-aggregated realized-volatility function and an intraday liquidity/
  activity proxy — smaller in scope than triple_barrier.py was, reusing `engine.features.session_vwap`'s
  existing session-boundary logic.
- Real risk of appearing to "keep trying until something works" if not handled with the same discipline as
  every prior trial — mitigated by keeping the change narrowly scoped to the two features with a *specific,
  pre-existing, documented reason* to expect poor measurement (not chosen because they looked promising in
  ML1 — they were among the *weakest* per MDA/SFI, the opposite of cherry-picking a near-miss).
- Does not guarantee a different result — explicitly not oversold as likely to succeed, only as a fair test
  ML1 did not actually run.

## 6. The decision point

Per RESEARCH_RULES.md §5.7 ("wait for confirmation before making major architectural changes... unless continuing a
task already approved"), this is presented for explicit owner decision, not started:

- **Approve Tier 1** → next step would be a full pre-registration (exact realized-vol/liquidity formulas,
  thresholds fixed in advance) before touching any data, the same sequence ML1 itself followed.
- **Approve Tier 2** → a larger undertaking, its own pre-registration, acknowledged as less strongly justified
  by mechanism than Tier 1.
- **Decline both** → ML1's conclusion stands as the final word on this methodology; Phase 5 returns to
  awaiting a new reopening condition or further owner input.
