# Phase 5 — Idea #11 (Verified-Stickiness Defensive Filter) — Results

Pre-registration: `reports/PHASE5_H11_VERIFIED_STICKINESS_PREREGISTRATION.md`, written and committed
before any number below was computed. Tooling: `engine/features/queue_promotion.py::
QueuePromotionClassifier`, extended with the opt-in `verification_threshold` parameter (a level is
"verified" the first instant its net absorbed volume reaches 5 contracts while cancellation has not
caught up: `fill_volume >= 5 and cancel_volume < fill_volume`), plus a small diagnostic companion tracker
(`verified_from_promotion`) added transparently mid-pre-registration, before any data was seen, purely to
report the promised "cost of waiting" comparison. Run via `scripts/test_h11_verified_stickiness.py`. Same
four 2020 days as every prior test this cycle, same 2s classification window, first 300,000 events each
(discovery/falsification only, RESEARCH_RULES.md 0.20).

## Results — H11 primary (verified from `t_v` vs. unconditional baseline from `t_0`)

Sign convention (unchanged): **positive = continuation, negative = reversion**. `diff = mean(verified) -
mean(baseline)`; **the prediction is negative** (verification should identify more-reversionary levels).

| Day | n verified / baseline | 100ms diff (p) | 500ms diff (p) | 1s diff (p) | 5s diff (p) | 30s diff (p) |
|---|---|---|---|---|---|---|
| 2020-01-02 | 610 / 25,948 | **+0.073 (0.000) SIG** | **+0.085 (0.000) SIG** | **+0.067 (0.000) SIG** | +0.048 (0.059) ns | −0.008 (0.957) ns |
| 2020-03-13 | 607 / 63,044 | **−0.204 (0.000) SIG** | **−0.332 (0.000) SIG** | **−0.292 (0.001) SIG** | −0.150 (0.255) ns | +0.104 (0.782) ns |
| 2020-06-15 | 1,287 / 33,177 | **+0.030 (0.047) SIG** | +0.046 (0.054) ns | +0.054 (0.108) ns | −0.036 (0.631) ns | −0.178 (0.191) ns |
| 2020-03-20 | 951 / 58,748 | +0.035 (0.197) ns | +0.002 (0.961) ns | −0.048 (0.307) ns | +0.029 (0.678) ns | +0.185 (0.294) ns |

Unlike H7c's round-number partition, **these horizons do not collapse to identical values** — verified
promotions occur at genuinely different, spread-out timestamps (a threshold-crossing event, not a fixed
window boundary), so mid-price has time to move between checks even on this large-tick instrument. All
five horizons here are treated as (imperfectly) independent measurements, not three.

## Reading against the pre-registered criteria

**This result actively falsifies H11, per the bar set in advance.** The pre-registration's falsification
criterion was: *"verified-cohort markout is less reversionary (more continuation-like) than the
unconditional baseline on a majority of days/horizons."*

Direction (sign of diff) by day, across all 5 horizons:

- 2020-01-02: 4 of 5 positive (wrong direction) — **and 3 of those are cleanly significant, p=0.000**.
- 2020-03-13: 4 of 5 negative (right direction) — **and 3 of those are cleanly significant, p≤0.001**.
- 2020-06-15: 3 of 5 positive (wrong direction), one significant (p=0.047).
- 2020-03-20: 4 of 5 positive (wrong direction), none significant.

**3 of 4 days show a majority-positive (wrong-direction) pattern — a majority of days, exactly the
pre-registered falsification threshold — and the wrong-direction effect on 2020-01-02 is at least as
statistically clean (p=0.000 at three horizons) as the right-direction effect on 2020-03-13 (p≤0.001 at
three horizons).** This is not a case of "mostly null, one good day" (H7c's pattern) — it is two days each
independently producing strong, opposite-signed, statistically significant effects, with a third day
leaning the same wrong direction and a fourth showing no significant effect either way. The confirmation
bar (≥2 of 4 days significant in the *predicted* negative direction) is also not met — only 1 of 4 days
achieves that.

## Why this matters more than a simple non-replication: a mechanistic ambiguity in the operationalization

Reading the diagnostic ("cost of waiting," `t_0` vs. `t_v` for the same verified promotions) alongside the
primary result surfaces a genuine, previously-unconsidered problem with how "verified" was operationalized,
not just noise:

- **On 2020-03-13** (the day matching the prediction), the verified cohort is *already* unusually
  reversion-leaning at `t_0` (mean 0.018 at 100ms) relative to that day's full unconditional baseline
  (mean 0.259 — strongly continuation-leaning overall), and becomes *more* reversionary still by `t_v`
  (mean −0.072 at 500ms). This is consistent with the source theory: a level that goes on to absorb
  significant volume is a genuine defensive wall, and waiting to confirm it sharpens the reversion signal.
- **On 2020-01-02** (the day contradicting the prediction), the verified cohort is *also* already less
  continuation-leaning than baseline at `t_0`, but the sign story is different, and absorbing ≥5 contracts
  quickly does **not** subsequently produce reversion — if anything the verified cohort trends slightly
  toward continuation from `t_0` to `t_v` at short horizons.
- **The threshold-crossing condition (`fill_volume >= 5 and cancel_volume < fill_volume`) does not
  distinguish two mechanistically opposite readings of "a level absorbing a lot of volume fast":** (a) a
  genuine defensive wall holding under pressure (the source document's intended reading, favoring
  reversion — idea #11/#14's H22 story), versus (b) an aggressive metaorder or one-sided flow *consuming*
  the level as part of a continuing push (idea #18's "signed-flow persistence" / #5's "forced flow into a
  thinning book" story, favoring continuation). Fast absorption is consistent with both. **This
  operationalization cannot tell them apart, and the day-to-day sign flip is consistent with different days
  being dominated by different underlying processes** — plausibly connected to that day's overall
  order-flow regime (idea #18), not captured at all by the volume-threshold definition used here. This is
  a mechanism-level finding in its own right, not merely a statistical artifact to shrug off.
- **Only a small, inconsistent fraction of "verified" promotions go on to be classified "sticky" at the
  existing fixed window's end** — 2020-01-02: 66/610 (10.8%), 2020-03-13: 142/607 (23.4%), 2020-06-15:
  31/1,287 (2.4%), 2020-03-20: 130/951 (13.7%). Early verification and eventual window-end "stickiness"
  are related but far from redundant, and their relationship itself varies substantially by day —
  additional, independent evidence that a single volume threshold is not cleanly separating one consistent
  mechanism.

## Interpretation

**H11, as operationalized here (a bare volume-absorption threshold, "≥5 contracts absorbed net of
cancellation"), is REJECTED.** It does not merely fail to confirm — it produces a statistically clean
effect in the *wrong* direction on the majority of days tested, at a strength matching the one day that
supports the prediction. The source document's claim ("verify a wall before trusting it, and it will
resist better than an unverified one") is not supported by this test. The most likely explanation, per the
mechanistic reading above, is that the operationalization conflates two opposite real phenomena (defensive
absorption vs. aggressive consumption) that a bare volume threshold cannot distinguish — **not** that
verified-stickiness-as-a-concept is meaningless, but that this specific, simple test of it is
mechanistically underspecified. A better test would need to condition on signed aggressor-flow character
(idea #18) at the moment of absorption, to separate "large size absorbed by two-sided, decelerating flow"
(closer to true defense) from "large size absorbed by persistent one-sided flow" (closer to consumption) —
explicitly flagged as a **follow-up hypothesis, not run here**, to avoid turning this rejection into an
uncontrolled search for whatever recombination produces a positive result.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- The threshold value (5 contracts) was fixed in advance and not searched — a different threshold might
  behave differently, but testing that now would be exactly the threshold-shopping the pre-registration
  explicitly ruled out. If idea #11 is revisited, it should be via the signed-flow-conditioned refinement
  above, not a threshold sweep of the same definition.
- Signal-level diagnostic only (RESEARCH_RULES.md 0.16) — no fill probability, queue position at entry, execution
  cost, or window constraint applied; and, as flagged in the pre-registration, this test does not model
  whether a hypothetical passive order resting at the level would itself have been filled during the
  absorption window (RESEARCH_RULES.md 0.7) — a materially different, later question.
- The day-to-day sign flip means **no claim is made here about which regime (2020-01-02-like or
  2020-03-13-like) is more representative of any future trading day** — that would require the regime
  estimators already built (`engine/features/regime.py`) to condition on, which this test deliberately did
  not do (see follow-up above).

## Classification

**H11 (as operationalized): REJECTED.** Falsified per the pre-registered bar — a majority of days (3 of 4)
show the verified cohort *less* reversionary than the unconditional baseline, including one day with a
clean, highly significant effect in that wrong direction matching the strength of the one day supporting
the original prediction. This is reported as a genuine negative finding advancing the research (per
RESEARCH_RULES.md's "primary objective is to advance the research, not produce positive results"), with a specific,
falsifiable mechanistic explanation (absorption-source ambiguity) offered for why, rather than left as an
unexplained non-replication.

## Multiple-comparisons / variant-budget note

**Cumulative trial count: 4 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7 [H7a/H7b/H7c] =
trial 3, idea #11 = trial 4).
