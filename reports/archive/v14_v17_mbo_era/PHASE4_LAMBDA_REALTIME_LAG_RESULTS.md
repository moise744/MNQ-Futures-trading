# Phase 4 — Can a FAST, Real-Time Kyle's λ Serve as idea #12's Missing Regime Trigger? — Results

Pre-registration: `reports/PHASE4_LAMBDA_REALTIME_LAG_PREREGISTRATION.md`, written and committed before any
number below was computed. Tooling: `engine.features.regime.KyleLambdaEstimator` unchanged,
`window_trades=100` (Q23's already-established fast window), checkpoint cadence and wall-clock-duration
methodology identical to `scripts/test_q23_estimation_lag.py`. Six 2020 days: the four circuit-breaker days
already used in `reports/PHASE6_H13_STRESS_INTENSITY_RESULTS.md` plus two calm reference days. **2020 data
only** (discovery/falsification, RESEARCH_RULES.md 0.20).

## Headline result: genuinely two-sided, like Q23 before it

**Finding 1 (stress-discrimination): confirmed cleanly, even better than hoped.** **Finding 2 (wall-clock
speed): materially, substantially improved during actual stress — but still short of the "single-digit
seconds" bar needed to call it real-time, and directly comparable to (or exceeding) this entire project's
own longest studied forward-response horizon (30s).**

| Day | Median fast-window (ms) | p90 (ms) | Mean \|λ_fast\| | % checkpoints above calm ceiling (0.067) |
|---|---|---|---|---|
| 2020-03-09 (stress) | 30,052 | 61,966 | 0.146 | **97.0%** |
| 2020-03-12 (stress) | 14,487 | 28,999 | 0.168 | **97.5%** |
| 2020-03-16 (stress) | 10,446 | 19,827 | 0.522 | **97.8%** |
| 2020-03-18 (stress) | 29,398 | 55,551 | 0.284 | **98.6%** |
| 2020-01-02 (calm) | 283,262 | 651,647 | 0.033 | 0.0% |
| 2020-02-19 (calm) | 131,160 | 245,464 | 0.047 | 7.8% |

## Finding 1: stress-discrimination survives the switch to a fast, noisy window

**97.0–98.6% of rolling, 100-trade λ checkpoints on all four circuit-breaker days exceed the calm-cluster
ceiling established with the slower, retrospective 500-trade snapshot; 0.0% and 7.8% do on the two calm
days.** This is not a marginal or partial result — the separation is essentially as clean with the fast,
noisy window as it was with the slow, reliable one. **The stress-intensity finding from
`reports/PHASE6_H13_STRESS_INTENSITY_RESULTS.md` fully survives the shift to a real-time-candidate window
size.** This specific concern from that report's own limitations section is resolved, positively.

## Finding 2: speed improves substantially during stress, but not enough

**The a priori mechanism was correct**: circuit-breaker days do fill the 100-trade fast window materially
faster than calm days — **10.4–30.1 seconds median, versus 131–283 seconds on the calm reference days, a
9x–27x speedup.** The falsification condition as literally stated ("wall-clock speed on the circuit-breaker
days is not materially faster than the calm-day baseline") does **not** fire — speed is clearly,
substantially better during genuine stress.

**But the aspirational confirmation bar ("ideally low enough — single-digit seconds or less — to plausibly
support a same-session trading decision") is not met either.** Median lag remains 10.4–30.1 seconds across
all four stress days, and the p90 figures (19.8–62.0 seconds) show this is not even a reliable floor — a
meaningful fraction of the time, even during acute stress, the reading takes signficantly longer still.

**The most decisive way to read this number is against this project's own conventions, not an arbitrary
external bar**: every forward-response measurement this entire cycle has used tops out at a **30-second**
horizon (100ms/500ms/1s/5s/30s, used in every single Phase 5 trial without exception). **A median lag of
10.4–30.1 seconds just to obtain one reading is comparable to, or exceeds, the entire horizon range this
project treats as relevant for measuring a mechanism's forward consequences.** If it takes as long to
detect the regime as it takes for a fast microstructure event's effects to fully play out, a trigger built
on this reading cannot arrive early enough to act on anything operating at the 100ms–5s timescales that
dominate this cycle's other findings, and even a 30s-horizon opportunity would be substantially consumed
before the trigger fires.

## Interpretation

**Neither pre-registered falsification condition fires in isolation, but the practical conclusion is
still negative for idea #12's purposes.** This is reported precisely, not rounded in either direction: the
speed problem Q23 found is not a fixed, day-activity-independent constant (it responds exactly as expected
to genuine stress), but it does not improve *enough* to cross the threshold that would make a real-time λ
trigger practically usable for a fast, microstructure-timescale mechanism like idea #12's overreaction-fade.
**This closes out idea #12's blocking condition for a second, independent, well-quantified reason** — not
because regime information is unmeasurable or the stress-detection signal is unreliable (both are shown
here to be fine), but because reliably *obtaining* that information, even under the most favorable
(genuinely stressed) conditions tested, takes longer than the timescale on which this project's own
mechanisms are shown to operate.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- Only one stress episode (March 2020) is represented — whether a *different* future stress event would
  produce comparably fast trade arrival is untested and cannot be assumed (RESEARCH_RULES.md 0.20's cross-regime
  limitation applies here as it did to the retrospective stress-intensity finding).
- Does not test a smaller fast window than 100 trades (e.g. 20–50) — a natural follow-up already flagged as
  a separate, not-yet-attempted trial by `reports/PHASE4_Q23_ESTIMATION_LAG_RESULTS.md` itself, and not
  pursued here to avoid the exact "tune after seeing a negative result" move both this and that
  pre-registration ruled out in advance. A smaller window would very plausibly reduce the wall-clock lag
  further, at the cost of a noisier reading — whether the 97%+ discrimination rate would survive a further
  shrink is a real, open, testable question for a future session, not assumed either way here.
- Does not test whether the trigger, even if fast enough, would produce a *reliable* fade/follow
  classification in real trading conditions — only whether a reading could exist quickly enough to matter.

## Classification

**PARTIALLY ANSWERED, net negative for idea #12's practical viability.** Stress-discrimination:
**CONFIRMED** to survive a fast window (97–99% vs. 0–8%). Wall-clock speed: **materially, genuinely
improved** during real stress (9x–27x faster than calm days) **but still insufficient** relative to this
project's own studied timescales (10.4–30.1s median against a 30s longest-horizon convention). **Idea #12
remains BLOCKED**, now for a specific, well-quantified, twice-independently-confirmed reason (Q23's original
calm-day measurement plus this session's stress-day measurement), rather than an assumption inherited from
session 22 alone.

## Multiple-comparisons / variant-budget bookkeeping

**A genuinely new question, not a replication or parameter retune of any existing trial — consumes one
slot: trial 13 of 18.**
