# Phase 4 — Can a FAST, Real-Time Kyle's λ Serve as idea #12's Missing Regime Trigger? — Pre-Registration

**Written and committed before any of the numbers below are computed or inspected.** This is "Option 1"
from `reports/PHASE4_PROJECT_LEVEL_ASSESSMENT_v2.md` §3/§5: the one specific, bounded, well-motivated test
identified after the corpus-extension arc (sessions 25-27) closed out every other flagged candidate.

## 1. The question, precisely, and why it is answerable now and not before

Idea #12 (overreaction-fade in a transitory regime) has been BLOCKED since `reports/PHASE4_Q23_ESTIMATION_
LAG_RESULTS.md` (session 22) found that a 100-trade fast window, while carrying genuine statistical lead-time
value (correlation with a 1000-trade slow window does not decay out to 30s), is often far too slow in
**wall-clock terms** to serve as a real-time trigger: median time to accumulate 100 trades ranged **15.6
seconds (busiest day) to 278.2 seconds (quietest day)** across the four standard 2020 days. That result was
never estimator-specific in its practical conclusion — it applied to both η and λ, measured only on
ordinary trading days.

`reports/PHASE6_H13_STRESS_INTENSITY_RESULTS.md` (session 27) then found that Kyle's λ, computed
**retrospectively** with a slower, more reliable 500-trade window over a single end-of-replay snapshot,
cleanly separates the four actual 2020 COVID circuit-breaker halt days (|λ| = 0.109–0.281) from a five-day
calm cluster (|λ| ≤ 0.067). That report explicitly flagged what it could not answer: *"does not measure the
real-time lag of a window_trades=500 λ estimator... a 500-trade λ window would very plausibly be slower
still on quiet days."*

**Two things point the same direction and make this test worth running now**: (a) Q23's own wall-clock
measurement was taken on *ordinary* days — a genuine stress event, by construction, has far higher trade
arrival rates, so the same 100-trade window should fill *faster*, not slower, exactly when a trigger would
be needed most; and (b) this has never actually been measured on the days that matter (the circuit-breaker
days themselves). This test measures it directly rather than assuming it.

## 2. Hypothesis, stated precisely

**Reuses `engine.features.regime.KyleLambdaEstimator` completely unchanged**, at `window_trades=100` — the
same fast window already established and measured in Q23 (not a new tuning choice) — run as a **rolling**
estimator with checkpoints every 50 trades once warm (identical cadence and wall-clock-duration measurement
method as `scripts/test_q23_estimation_lag.py`), rather than the single end-of-replay snapshot the
stress-intensity test used.

**Two things are measured, on each day:**

1. **Wall-clock speed**: the median time (ms) to accumulate the 100-trade fast window, at each checkpoint —
   identical methodology to Q23's `fast_window_durations_ns`.
2. **Stress-discrimination under the faster, noisier window**: the fraction of a day's rolling checkpoint
   |λ| readings that exceed the calm-cluster ceiling already established in the stress-intensity test
   (0.067) — testing whether the clean separation found with the slower 500-trade snapshot survives when
   the window is shrunk to something fast enough to matter in real time.

## 3. Day selection

**The four circuit-breaker days already used in the stress-intensity test** (2020-03-09, 03-12, 03-16,
03-18 — exogenously dated, not self-selected) **plus two calm reference days**: 2020-01-02 (already has a
published Q23 wall-clock number, 278.2s, for direct continuity) and 2020-02-19 (already has a published
single-snapshot |λ|=0.042 from the stress-intensity test's calm cluster). Six days total, first 300,000
events each.

## 4. Falsifiable prediction

**If fast λ can serve as idea #12's missing trigger:**
- Wall-clock median time to fill the 100-trade window on the circuit-breaker days should be **materially
  faster** than the calm-day figures already on record (15.6–278.2s), ideally low enough (single-digit
  seconds or less) to plausibly support a same-session trading decision.
- A clear majority of each circuit-breaker day's rolling |λ| checkpoints should still exceed the 0.067 calm
  ceiling, showing the stress-detection signal survives the switch from a slow, reliable snapshot to a fast,
  noisy rolling reading.

**Falsification:**
- If wall-clock speed on the circuit-breaker days is **not** materially faster than the calm-day baseline —
  meaning even genuine acute stress doesn't reliably speed up trade arrival enough to matter — the practical
  constraint Q23 found is confirmed as day-activity-independent, not specifically a "calm day" problem, and
  idea #12 remains blocked for the same reason as before.
- If the fraction of stress-day checkpoints exceeding the calm ceiling is low (i.e., the fast/rolling window
  is too noisy to reliably distinguish stress from calm even when speed is adequate), the retrospective
  finding does not survive the shift to a usable real-time form, and idea #12 remains blocked for a related
  but distinct reason (signal quality, not speed).
- Either failure mode is reported as such, not blended into a single vague verdict — they have different
  implications for whether a different window size might still work.

## 5. What would NOT count as a fair test

- Tuning `window_trades` (100), the checkpoint cadence (50 trades), or the 0.067 calm-ceiling threshold
  after seeing a result — all fixed, reused unchanged from Q23 and the stress-intensity test.
- Treating a positive result as validating idea #12 outright — this establishes only whether a real-time
  trigger *candidate* exists; idea #12 itself would still need its own full pre-registration, testing, and
  passage through Phase 5 Steps 1-12 before being anywhere near a strategy rule.
- Using 2026 data — forbidden regardless of outcome (RESEARCH_RULES.md 0.20).

## 6. Variant-budget bookkeeping

**This is a genuinely new question — not a replication of an existing trial's day-sample, and not a
parameter retune of an existing result (the 100-trade window and 0.067 threshold are both reused verbatim
from other, already-completed trials, applied here to answer a question neither of those trials asked).
Consumes one variant-budget slot: trial 13 of 18.**
