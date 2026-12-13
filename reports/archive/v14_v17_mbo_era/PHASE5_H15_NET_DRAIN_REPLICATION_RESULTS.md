# Phase 5 — Replication of Idea #15 (Best-Level Net Order Flow) — Results

Pre-registration: `reports/PHASE5_H15_NET_DRAIN_REPLICATION_PREREGISTRATION.md` (day selection reused
verbatim from `reports/PHASE5_H1_POST_TOUCH_REPLICATION_PREREGISTRATION.md`, fixed before this
pre-registration existed). Tooling unchanged (`engine/features/net_drain.py::NetDrainTracker`,
`block_bootstrap_difference`), run via `scripts/test_h15_net_drain_replication.py`, which calls the exact
same `run()` function as the original trial. **2020 data only** (discovery/falsification, RESEARCH_RULES.md 0.20).

## Headline finding, stated plainly

**This replication weakens, rather than confirms, the "power-imbalance" explanation offered in
`reports/PHASE5_H15_NET_DRAIN_RESULTS.md`.** Sign consistency is fairly good (7 of 9 new days show the
predicted-direction sign), but the pre-registered falsification trigger fired: **a well-powered new day
(2020-05-01, n=4,404 cases — comparable in scale to the original set's own non-significant 2020-03-13,
n=4,210) reaches significance in the *wrong* direction**, not merely non-significance. This is reported
honestly per the pre-registration's own stated bar, not smoothed over.

## Results across all nine new days

| Day | n cases / controls | case mean | control mean | diff | p | Reading |
|---|---|---|---|---|---|---|
| 2020-02-03 | 1,924 / 1,327 | −0.473 | −0.391 | −0.082 | 0.233 | same sign, ns |
| 2020-04-01 | 5,193 / 929 | −0.206 | −0.143 | −0.063 | 0.066 | same sign, ns (closest to sig.) |
| 2020-05-01 | 4,404 / 1,097 | −0.090 | −0.209 | **+0.119** | **0.028** | **opposite sign, SIGNIFICANT** |
| 2020-07-01 | 3,854 / 2,965 | −0.305 | −0.242 | −0.064 | 0.131 | same sign, ns |
| 2020-08-03 | 2,547 / 1,574 | −0.230 | −0.154 | −0.075 | 0.365 | same sign, ns |
| 2020-09-01 | 2,599 / 1,973 | −0.310 | −0.306 | −0.004 | 0.983 | same sign (negligible), ns |
| 2020-10-01 | 3,809 / 1,534 | −0.184 | −0.086 | **−0.097** | **0.044** | **same sign, SIGNIFICANT** |
| 2020-11-02 | 1,671 / 631 | −0.038 | +0.098 | −0.137 | 0.109 | same sign, ns (largest magnitude) |
| 2020-12-01 | 4,706 / 3,221 | −0.342 | −0.360 | +0.018 | 0.720 | opposite sign (negligible), ns |

**Sign count: 7 of 9 new days show the predicted-direction sign, 2 show the opposite.** Of the two
significant results, one is in the predicted direction (2020-10-01) and one is in the wrong direction
(2020-05-01).

## Reading against the pre-registered criteria

**§4's falsification condition — "a new day with a large case count fails to reach significance or reaches
it in the wrong direction" — is met.** 2020-05-01's case count (4,404) sits squarely in the same range as
the original set's largest non-significant day (2020-03-13, n=4,210), demonstrating that a comparably
well-powered day is fully capable of producing a clean, significant result in the *opposite* direction, not
merely failing to reach significance from lack of power. **This directly contradicts the "these three days
were simply too small to detect a real effect" reading from the original trial** — one of them, replicated
at similar power on a different day, doesn't fail to detect the effect; it detects the opposite of it.

**At the same time, the sign-consistency reading (7/9) is not nothing** — a majority of new days do lean the
predicted direction, just weakly and mostly without reaching significance. This is a genuinely mixed
picture, not a clean reversal (contrast with idea #3's sweep-depletion result, which cleanly flipped sign)
and not a clean confirmation (contrast with trial 12's post-touch replenishment replication, 28/30 cells
agreeing).

## Combined picture across all thirteen 2020 days now tested (original 4 + these 9)

| Outcome | Count |
|---|---|
| Significant, predicted direction | 2 (2020-01-02, 2020-10-01) |
| Significant, wrong direction | 1 (2020-05-01) |
| Not significant, predicted-direction sign | 8 |
| Not significant, wrong-direction sign (negligible magnitude) | 2 (2020-03-20 original ~0.000, 2020-12-01) |

**2 of 13 days reach significance in the predicted direction, 1 of 13 in the wrong direction, and the
remaining 10 are non-significant** (most leaning the predicted sign, weakly). This is a materially weaker
picture than trial 12's replication produced for the post-touch replenishment finding, and is closer in
character to idea #18's own fate after its replication (`reports/PHASE5_REPLICATION_RESULTS.md`): a real,
non-trivial directional lean that does not survive as a reliable, individually-significant effect across an
extended sample, with at least one clean contradiction.

## Interpretation

**The "power-imbalance, real-but-hidden effect" explanation offered in the original trial is not supported
by this replication — downgrade, not confirm.** A comparably-powered new day does not merely fail to
replicate; it produces a significant result in the opposite direction. The more honest reading, updating
the original trial's own framing: **2020-01-02's clean, large, significant result looks more like the
strongest draw from a noisy, weakly-directional population than like the well-powered instance of a
reliable effect that the other days were simply too small to detect.** The underlying sign-lean (mostly
negative, i.e. depleting levels are somewhat associated with an imminent tick-step) may still be real in a
weak, population-average sense — 7 of 9 new days agree in sign — but it is not reliable enough, on this
evidence, to be treated as a dependable leading indicator on any given day.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- Still a retrospective mechanism diagnostic, not a forward-actionable predictive test (unchanged limitation
  from the original trial).
- Does not include latency, fill probability, queue position, or window realism.
- Does not rule out a genuine, weak population-level association — only that it is not reliable enough
  day-to-day to trust as originally hoped.

## Classification

**H15: remains NULL/INCONCLUSIVE, with the specific "power-imbalance" explanation for the original result
now weakened by a clean, well-powered contradiction.** Unlike trial 12 (upgraded to REPLICATED by the same
kind of extended-sample test), idea #15 does not earn an upgrade — if anything, confidence in the original
2020-01-02 result being representative should decrease slightly, not increase. This is the correct,
falsification-first outcome of applying the same corpus-extension method evenhandedly to a second
candidate: it does not always produce a positive replication, and reporting the negative case with equal
rigor is what keeps the method honest.

## Multiple-comparisons / variant-budget bookkeeping

Replication of an existing trial (8), not a new hypothesis, per the pre-registration. **Cumulative trial
count remains 12 of 18.**
