# Phase 6 — Looking for a Better Regime Proxy Than a Calendar Label (exploratory)

`reports/PHASE5_REPLICATION_RESULTS.md` ruled out "calm calendar day vs. crash-week calendar day" as a
regime proxy for idea #18 / idea #14-H22 -- neither mechanism's significance pattern tracked that label.
Session 9's memory flagged the natural next step: use the mechanism-grounded regime estimators already
built in Phase 3 (`engine/features/regime.py` -- R(h), η, VR, Kyle's λ), which is what the hypothesis
register's own Section 2 says should determine regime, instead of a calendar guess.

**This is explicitly Phase 6 "find the conditions" exploration, not a new Phase 5 hypothesis test, and
not a claim of a validated conditioning rule.** With only 5 days of data (4 of which have an idea #18 /
idea #14-H22 result to compare against), any pattern found here is a candidate worth a properly
pre-registered, out-of-sample follow-up -- not a finding to act on. Stated this plainly before showing
the numbers, not after, so the framing can't be read as hedging a disappointing result.

## Data: all four Section 2 estimators, all five corpus days, run via `scripts/check_regime_agreement.py`

| Day | Label | R(h) class | η (value) | VR(k=5) (value) | Kyle's λ | idea #18 result | idea #14/H22 result |
|---|---|---|---|---|---|---|---|
| 2020-01-02 | orig. calm | follow | follow (0.583) | fade (0.809) | **-0.040** | **sig. POSITIVE** (4/5 horizons) | not significant |
| 2020-03-13 | orig. stress | fade | follow (0.659) | follow (1.156) | **-0.203** | not significant | **sig. HOLDS** (4/5 horizons) |
| 2020-06-15 | new "calm" | follow | follow (0.637) | neutral (1.009) | **-0.087** | sig. NEGATIVE at 5s (opposite) | sig. HOLDS at 5s only |
| 2020-03-20 | new "stress" | fade | follow (0.669) | fade (0.599) | **-0.285** | sig. NEGATIVE at 5s (opposite) | HOLDS direction, not sig. |
| 2026-01-02 | dev (not tested against #18/#22) | follow | follow (0.633) | fade (0.528) | -0.053 | -- | -- |

## Observation (candidate pattern, not a finding)

**η is uninformative across all five days** -- it reads "follow" every time (0.58-0.67), never
discriminating between days at all. This matches session 8's finding that η behaves like a
persistently-biased estimator on this corpus rather than a genuine regime switch, at least at this
window setting (500-trade trailing window). R(h)'s summary classification and VR both flip around
without an obvious relationship to which mechanism "won" that day.

**Kyle's λ is negative on every single day tested, and its magnitude has a suggestive ranking**: the one
day idea #18 (continuation) clearly won, 2020-01-02, has by far the smallest magnitude (-0.040). The
three days that showed either a significant *reversion* signal (idea #18 flipping sign) or support for
idea #14/H22 (absorption/reversion) all have larger magnitudes: -0.087, -0.203, -0.285. Economically this
is plausible, not just numerology: a more negative λ means aggressor-driven price changes tend to revert
more at the very next trade -- exactly the tick-level bid-ask-bounce/mean-reversion signature this
project has already found evidence for independently (`reports/PHASE3_BASELINE_MARKOUTS.md`'s
tick-quantized medians; `reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md`'s top-of-book stickiness). A day
where that local reversion is *stronger* (more negative λ) is a mechanistically reasonable candidate for
"the day absorption dominates over continuation."

**This is one ranking of five points, nothing more.** It is not a monotonic dose-response relationship
that could be tested statistically as-is (there is no significance test that makes sense on n=5 hand-
picked days), it was not pre-registered before looking at the day-level results being explained, and the
two "wrong-direction-for-idea-#18" days (06-15, 03-20) have λ magnitudes that overlap with each other in
a way that doesn't cleanly separate "idea #18 fails a little" from "idea #18 fails a lot." Treating this
as more than a lead would repeat exactly the mistake `reports/PHASE5_REPLICATION_RESULTS.md` just
corrected for the calendar-label story.

## What a real test of this would require (not done here)

1. **Pre-register the exact rule** (e.g. "compute Kyle's λ over the first 500 trades of the day; if
   |λ| > threshold X, predict idea #14/H22 wins; predict idea #18 otherwise") *before* looking at any
   additional day's #18/#22 result.
2. **Test on new, not-yet-examined 2020 days**, out of sample from the five used to generate this
   candidate ranking -- the five days above cannot be used to both generate and validate the same rule.
3. **Determine the threshold from theory or a much larger sample**, not by eye-fitting it to separate the
   five points already in hand (which would be the exact data-snooping the theory-first discipline exists
   to prevent).

## Consequence for the framework right now

- **Idea #18 and idea #14/H22's classifications stand as corrected in `reports/
  PHASE5_REPLICATION_RESULTS.md`** -- this exploration does not change either verdict; it only proposes
  a candidate direction for a *future*, properly pre-registered conditioning test.
- **η's apparent lack of discriminative power across 5 days (not just the 3 from session 8) strengthens
  the case that it is the weak link among the four Section 2 estimators** on this corpus, at its current
  window setting -- worth a dedicated look (e.g. shorter/longer trailing windows) before relying on it
  for anything.
- Recorded here specifically so this lead is not lost, and specifically so it is not mistaken for more
  than it is if picked up again later.
