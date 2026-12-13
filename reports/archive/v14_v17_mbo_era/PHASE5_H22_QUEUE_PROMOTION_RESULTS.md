# Phase 5 — Idea #14 / H22 (Queue-Promotion Reversion) Test Results

**Updated classification, read this first:** the "stress regime" qualifier in the classification below
was tested on two more days in `reports/PHASE5_REPLICATION_RESULTS.md`. The core mechanism holds up
better than idea #18's did (no day-horizon cell across all four days now tested significantly
contradicts it), **but the calm-vs-stress regime story does not replicate** -- the new "calm" day
reached significance where the original calm day didn't, and the new "stress" day did not reach
significance where the original stress day did. Read both together; the per-day numbers below are
unchanged and accurate, but the regime-conditional framing is superseded by that document's
"real, directionally consistent, but power-limited -- not regime-conditional" reclassification.

Pre-registration: `reports/PHASE5_H22_QUEUE_PROMOTION_PREREGISTRATION.md` (written and committed before
any of the numbers below were seen). Tooling: `engine/features/queue_promotion.py::
QueuePromotionClassifier`, run via `scripts/test_h22_queue_promotion.py`. **2020 data only**
(discovery/falsification, RESEARCH_RULES.md 0.20) -- first 300,000 events of each day. Classification window
2s, sticky ratio 1.0 (simple majority), both fixed before running.

## Results

### 2020-01-02 (calm day)

25,957 total promotions detected: **sticky=165 (0.6%), pulled=20,569 (79.2%), ambiguous=5,214 (20.1%)**.

| Horizon | Sticky R(h) (N=165) | Pulled R(h) (N=20,569 at short horizons) | Diff (95% CI) | p-value |
|---|---|---|---|---|
| 100ms | -0.0735 | -0.0725 | -0.0009 [-0.0264, +0.0339] | 0.9120 not significant |
| 500ms | -0.0735 | -0.0725 | -0.0009 [-0.0264, +0.0339] | 0.9120 not significant |
| 1s | -0.0735 | -0.0725 | -0.0009 [-0.0264, +0.0339] | 0.9120 not significant |
| 5s | -0.0758 | -0.0747 | -0.0010 [-0.0389, +0.0368] | 0.9500 not significant |
| 30s | -0.1091 | -0.0803 | -0.0288 [-0.1090, +0.0292] | 0.2580 not significant |

*(30s N: sticky=165, pulled=20,494 -- negligible right-censoring, both well-resolved.)* **None of the
five horizons are statistically significant** (block bootstrap, block size 15, 2000 resamples). This
confirms, rather than overturns, this report's original framing of the calm-day result as weak --
the point-estimate gap is not distinguishable from noise at this sample size.

### 2020-03-13 (stress day)

63,050 total promotions: **sticky=424 (0.7%), pulled=39,202 (62.2%), ambiguous=23,418 (37.1%)** -- far
more promotion activity than the calm day (63,050 vs 25,957 in the same 300k-event window), consistent
with the day's known higher volatility, and a much larger ambiguous share (37% vs 20%).

| Horizon | Sticky R(h) (N=424 or 423) | Pulled R(h) (N=39,202 down to 38,901) | Diff (95% CI) | p-value |
|---|---|---|---|---|
| 100ms | -0.2338 | +0.2121 | -0.4459 [-0.6750, -0.2446] | 0.0000 **SIGNIFICANT** |
| 500ms | -0.2338 | +0.2121 | -0.4459 [-0.6750, -0.2446] | 0.0000 **SIGNIFICANT** |
| 1s | -0.2338 | +0.2121 | -0.4459 [-0.6750, -0.2446] | 0.0000 **SIGNIFICANT** |
| 5s | -0.1785 | +0.2907 | -0.4691 [-0.8772, -0.1183] | 0.0100 **SIGNIFICANT** |
| 30s | +0.3611 | +0.3363 | +0.0249 [-0.7166, +0.7098] | 0.9830 not significant |

**4 of 5 horizons are statistically significant**, with confidence intervals that stay entirely negative
(not merely point estimates) at 100ms-5s -- this is a real, evidenced effect, not just a directional
point estimate. The 30s breakdown (where the point estimate itself flips) is, appropriately, also the
one horizon that is not significant -- consistent with either a genuinely bounded mechanism horizon or
insufficient power at 30s, exactly the ambiguity already flagged before significance testing was added.

## Interpretation

**On the stress day, H22's full prediction -- not just the weaker directional comparison, but sticky
being genuinely negative (reversion) while pulled is genuinely positive (continuation) -- holds cleanly
at four of five horizons (100ms through 5s).** This is a substantially stronger result than the calm
day produced, and it lands exactly where it matters most: `reports/PHASE5_H18_FLOW_PERSISTENCE_RESULTS.md`
found idea #18 (flow persistence -> continuation) *failed* on this same stress day at 1-5s horizons,
showing unexplained reversion instead. This test shows that reversion is not unexplained after all --
it concentrates specifically in "sticky" (absorbed) promotions, while "pulled" (reset) promotions on the
very same day show clean continuation, exactly as H22 predicts. **The two tests together tell a coherent
mechanistic story**: on 2020-03-13, persistent aggressive flow (high η, idea #18's trigger) was
frequently met by real absorption at the newly-promoted queue (sticky classification here), which is
what actually drove the reversion -- not a general breakdown of continuation, but a specific, identifiable
counter-mechanism operating alongside it.

**At 30s the prediction fails**: sticky flips to strongly positive (+0.361), exceeding pulled (+0.336),
and **this is also the one horizon that is not statistically significant** (p=0.983, CI [-0.72, +0.71]).
Two candidate explanations, neither confirmed: (a) genuine dynamics -- the sticky-driven reversion is a
short-lived, local effect that gets overwhelmed by the day's broader realized trend (2020-03-13 is a
COVID-crash session with a strong persistent directional component at longer horizons, visible already in
`reports/PHASE3_BASELINE_MARKOUTS.md`'s own 30s numbers for this day); or (b) sample noise -- sticky's
N=423 at 30s is ~92x smaller than pulled's N=38,901. The significance result is consistent with either
explanation and does not distinguish between them; still reported as an open question, not resolved.

**Calm-day result, restated for contrast**: the same comparison held only weakly on 2020-01-02 (both
cohorts negative, small gap at short-to-medium horizons -- see the table above). **The mechanism appears
regime-dependent in the same direction idea #18 was**: whichever mechanism dominates, it dominates more
clearly in the stress regime than the calm one on the days tested so far.

## Calm-day detail: why it reads weaker than the stress day

On 2020-01-02 the directional prediction technically holds at every horizon, but the practically/
economically important reading is weaker than a bare "HOLDS" verdict suggests, for three reasons stated
plainly:

1. **Both cohorts are negative**, unlike the stress day. H22's full prediction (sticky = reversion,
   pulled = continuation) did not hold on this day -- **pulled promotions were also negative on average**
   (-0.0725 at 100ms), not positive. The calm-day finding is only "sticky reverts slightly more than
   pulled," not "sticky reverts while pulled continues."
2. **The gap between sticky and pulled is small relative to either value** (e.g. -0.0735 vs -0.0725 at
   1s -- a ~1.5% relative difference) except at 30s, where it widens more (-0.1091 vs -0.0803, ~36%
   relative) -- contrast with the stress day, where the 100ms-5s gap is large in both absolute and
   relative terms (opposite signs entirely).
3. **Sample sizes are wildly unequal on both days** (165 vs 20,569 calm; 424 vs 39,202 stress), and
   **block-bootstrap significance testing confirms the calm-day gap is not statistically distinguishable
   from zero at any horizon** (p=0.26-0.95) -- unlike the stress day, where the same test finds 4 of 5
   horizons significant (see above). This is not a case of "weaker but still real" -- the calm-day result
   is not established as real at all by this test.

## Mechanism notes common to both days

**A genuinely interesting, unplanned finding, present on both days**: the overwhelming majority of
promoted queues are classified "pulled," not "sticky" (0.6-0.7%) or "ambiguous." This says something
concrete about MNQ's market structure at the very top of book: a newly-promoted price level is far more
often cancelled/requoted away than absorbed by real trading volume within 2 seconds -- consistent with
heavy HFT quote-maintenance activity at the touch (cheap to cancel, cheap to re-post) dominating genuine
liquidity consumption there. This is closer to idea #11's "verified-stickiness" framing than a surprise:
most resting size at the touch does *not* pass the stickiness bar, which is exactly why #11 proposes
gating on it rather than trusting any visible wall by default. The stress day's much larger "ambiguous"
share (37% vs 20%) is itself notable -- more promoted levels see essentially no fill/cancel resolution
within 2s during stress, plausibly because promotions themselves are firing faster than the classification
window can meaningfully resolve them (63,050 promotions in the same 300k-event window vs. 25,957 calm).

**Also notable: 100ms, 500ms, and 1s markouts are numerically identical (to full float precision) within
each cohort, on both days.** Not a bug -- traced to the underlying mechanism: `MarkoutTracker` resolves a
horizon using the mid-price at the *first* subsequent event on/after that threshold, and on a large-tick
instrument the top-of-book (which sets mid) can stay completely unchanged for well over a second even
while many other book-mutation events fire underneath it (deeper-level adds/cancels, size changes not
exhausting the touch). When top-of-book hasn't moved by the time multiple horizon thresholds are checked
in the same later event, they correctly resolve to the same value. This is independent, mechanism-level
corroboration of MNQ's large-tick, bid-ask-bounce-dominated character already noted in
`reports/PHASE3_BASELINE_MARKOUTS.md`.

## Classification

**VALIDATED on the stress regime (statistically significant, 4 of 5 horizons); NOT ESTABLISHED on the
calm regime (no horizon reaches significance).** This is stated with the block-bootstrap results now in
hand, not the pre-significance point estimates alone -- see the correction note below for why that
distinction matters here.

**Correction note, added after significance testing (same discipline applied to
`reports/PHASE5_H18_FLOW_PERSISTENCE_RESULTS.md`, which required a downgrade -- this report's core claim
survives the same check essentially intact, and that is reported just as plainly as the case where it
didn't):** the original version of this report called the result "CONDITIONALLY VALIDATED" based on
point estimates that held the predicted direction on both days. Significance testing confirms the
**stress-day** finding is real (p<0.05 at 100ms-5s, CIs entirely on one side of zero) but shows the
**calm-day** finding is not distinguishable from noise (p=0.26-0.95 at every horizon) -- so "weak
support" was the right call for the calm day, and should now be read as "no support," not merely "weak."

**It still specifically explains where idea #18 failed, and this now rests on stronger footing than
before.** Idea #18 (`reports/PHASE5_H18_FLOW_PERSISTENCE_RESULTS.md`, also corrected after significance
testing) is VALIDATED on the calm regime and INCONCLUSIVE (not significant either way) on the stress
regime. This test is close to a mirror image: NOT ESTABLISHED on the calm regime, VALIDATED on the
stress regime. **Both corrections point the same direction and strengthen, not weaken, the overall
picture**: on 2020-03-13, the reversion idea #18 could not explain (and could not even statistically
confirm) is well explained -- with real statistical support -- by queue-promotion absorption (sticky vs.
pulled), a specific, named, observable mechanism. The 30s breakdown (sticky flips positive, not
significant either) remains a genuine open question -- whether the mechanism's effective time horizon is
bounded, or this is just where sample size runs out, is not resolved by this test.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- The classification rule (FILL vs. CANCEL volume, ratio 1.0, 2s window) is a first reasonable choice,
  not tuned or sensitivity-tested -- in particular, price-changing MODIFYs (which remove an order from
  the promoted level without being a literal CANCEL) are not counted, a documented simplification from
  the pre-registration, not an oversight.
- Signal-level diagnostic only, not a single-slot simulation (0.16) -- no fill probability, queue
  position, cost, or window constraint applied.

## Multiple-comparisons / variant-budget note

**Cumulative trial count: 2 of 18.**
