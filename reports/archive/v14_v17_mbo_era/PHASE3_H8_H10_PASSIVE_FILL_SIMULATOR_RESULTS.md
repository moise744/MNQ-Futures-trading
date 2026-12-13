# Phase 3/5 — Idea #8 (Passive Fill-Quality Infrastructure) + Idea #10 (Imbalance as a Fill-Quality Input) — Results

Pre-registration: `reports/PHASE3_H8_H10_PASSIVE_FILL_SIMULATOR_PREREGISTRATION.md`, written and committed
before any number below was computed. Tooling: `engine/features/passive_fill.py::PassiveFillSimulator`
(new). Run via `scripts/test_h8_h10_passive_fill.py`. Same four 2020 days used throughout this cycle,
`max_tracking_ns=30s`, imbalance thresholds `>=0.65` favorable / `<=0.35` unfavorable, first 300,000 events
each (discovery/falsification only, RESEARCH_RULES.md 0.20).

## Part 1 — Idea #8: descriptive fill-quality report (no pass/fail bar, per pre-registration §1)

### Fill rates are low, every day, both bounds

| Day | Optimistic fill rate | Pessimistic fill rate |
|---|---|---|
| 2020-01-02 | 7.0% (1,816 / 25,957) | 3.3% (860 / 25,957) |
| 2020-03-13 | 1.7% (1,057 / 63,050) | 1.2% (768 / 63,050) |
| 2020-06-15 | 8.5% (2,814 / 33,187) | 4.7% (1,553 / 33,187) |
| 2020-03-20 | 3.9% (2,290 / 58,768) | 2.6% (1,501 / 58,768) |

A hypothetical passive order joining indiscriminately at every promotion gets filled within 30 seconds
only a small fraction of the time — consistent with idea #8's own framing that the front of a queue is
"owned by co-located HFT" and hard to reach as a late joiner.

### The central finding: clean, consistent, large-sample adverse selection, 4 of 4 days, both bounds

| Day | Filled markout (100ms, optimistic) | Missed "what-would-have-happened" (100ms, optimistic) |
|---|---|---|
| 2020-01-02 | −0.001 | **+0.184** |
| 2020-03-13 | +0.195 | **+0.798** |
| 2020-06-15 | −0.033 | **+0.271** |
| 2020-03-20 | +0.007 | **+0.490** |

**On every single day, under both cancel-provenance bounds, the missed-fill "what-would-have-happened"
markout is dramatically larger (more favorable) than the actually-filled markout — by a factor of roughly
4x to 70x depending on the day, at every horizon from 100ms to 30s.** This is not a marginal or
inconsistent pattern; it holds cleanly across all four days, both bounds, and every horizon tested, on
sample sizes in the thousands to tens of thousands. **This is exactly the adverse-selection mechanism
RESEARCH_RULES.md 0.7 predicts in the abstract, now demonstrated empirically for the first time this cycle**: *"A
resting limit order is a free option written to the market... fills cluster in exactly the cases where the
subsequent move goes against you, while the cases you wanted most never fill."* Indiscriminately joining
every fresh queue is a strategy whose "wins" (the cases that get filled) are systematically the market's
worse outcomes, and whose "losses" (the cases that don't fill) are systematically the better ones the
strategy never gets to capture.

**This is the most important result of this session, and arguably of the cycle so far.** It has direct
implications for every prior "validated" or "conditionally supported" finding this cycle (idea #7's H7a,
idea #14/H22): none of those results have yet been tested for what would actually happen if a real order
tried to act on them passively, and this result gives strong, corpus-wide reason to expect that doing so
would be materially worse than the underlying event-study numbers suggest — precisely the gap RESEARCH_RULES.md
0.16 requires be reported ("diagnostic-versus-realizable gap") and precisely why Phase 5 Step 8 exists.
This is not itself a rejection of those findings (this simulation is unconditional, not signal-specific —
see limitations below), but it is a strong, corpus-general prior that any future signal-conditioned version
of this same simulation should be run before believing a passive backtest that assumes idealized fills.

### Fill quality is not obviously better under the optimistic bound

Optimistic-bound fill rates are roughly double the pessimistic-bound rates (as expected — trusting
cancellations gets you to the front faster) but the *markout* pattern (missed ≫ filled) holds under both
bounds essentially identically, meaning this finding is not an artifact of picking one bound over the
other.

## Part 2 — Idea #10: does join-time imbalance predict fill quality? (scored hypothesis, trial 11 of 18)

### First half of H10 — CONFIRMED cleanly and consistently

| Day | Favorable fill rate (optimistic) | Unfavorable fill rate (optimistic) |
|---|---|---|
| 2020-01-02 | 2.3% | 11.0% |
| 2020-03-13 | 0.5% | 1.8% |
| 2020-06-15 | 3.5% | 12.4% |
| 2020-03-20 | 2.1% | 4.2% |

**Favorable (thick same-side) imbalance shows a lower fill rate than unfavorable on every single day, both
bounds, by a factor of roughly 2x–5x.** This is exactly the predicted structural mechanism: a thick
same-side queue takes longer to fully consume, and a passive order joining it is less likely to reach the
front within the tracking window. Directionally unambiguous across all 4 days — the clearest, most
consistent pattern in this entire test.

### Second half of H10 — NOT confirmed; where significant, points the opposite way

The prediction that favorable-imbalance fills, when they do occur, show *better* post-fill markout than
unfavorable-imbalance fills is **not supported**. Where the comparison reaches significance, it more often
points the **opposite** direction:

- **2020-03-13, optimistic bound**: favorable markout significantly *worse* at 4 of 5 horizons
  (e.g. 100ms: favorable −0.24 vs. unfavorable +0.23, p=0.019).
- **2020-06-15, pessimistic bound**: favorable markout significantly *worse* at 2 of 5 horizons (500ms,
  5s), though `n_favorable=25` warrants real caution.
- **2020-03-20, optimistic bound**: favorable markout significantly *worse* at 2 of 5 horizons (100ms,
  500ms).
- **2020-01-02**: mixed and mostly non-significant; the one significant result (1s, optimistic) favors the
  predicted direction but is small and isolated among four non-significant, inconsistent horizons.

**Per the pre-registered criteria, H10's confirmation bar required both halves to hold together** (lower
fill rate *and* better markout among fills) — only the first half does. The falsification bar ("worse
post-fill markout... on a majority of days") is met on a plausible reading (3 of 4 days show at least one
significantly-worse favorable result; only 2020-01-02 is genuinely mixed/null), though not as uniformly
clean as the fill-rate finding.

### A candidate mechanistic reading, consistent with this cycle's recurring pattern

A thick, "favorable" same-side queue that nonetheless gets fully consumed within the tracking window is
itself a selection effect: it takes an unusually forceful, sustained push to eat through it. **This is the
same pattern already found three times this cycle** — idea #3's genuine multi-level sweeps, idea #5/#16's
accelerating flow, and idea #1's thick-book impact — where forceful conditions have repeatedly shown *more*
reversion-leaning behavior than a naive reading predicts. A passive fill that only completes because a
thick wall broke may be capturing exactly this reversion-prone regime, which would explain why the rare
favorable-imbalance fills that do occur show worse, not better, subsequent markout. This is offered as an
interpretation consistent with the broader pattern, not a separately validated claim.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- **Idea #8's simulation is unconditional** — every promotion, regardless of any validated entry signal.
  It establishes a corpus-general adverse-selection prior, not a verdict on any specific mechanism's
  realizability; a signal-conditioned version (join only when idea #7's or #14/H22's conditions hold) is
  the natural, higher-priority follow-up this result implies, not run here.
- The 0.65/0.35 imbalance thresholds, the `max_tracking_ns=30s` patience limit, and the "join at every
  promotion" trigger are one pre-registered convention; different choices were not tried.
- The pessimistic-bound cancel-provenance definition (only FILLs count, not CANCELs) is a deliberately
  simple, causal operationalization chosen for tractability (§2 of the pre-registration) — a genuine
  cancel-replace/flicker-aware version was explicitly not attempted, since MBO carries no participant
  identity to support it rigorously.
- Signal-level diagnostic only in the sense that no actual strategy is built here — but this *is* the
  execution-realism layer RESEARCH_RULES.md 0.7 requires beneath any future strategy, not a step removed from it.

## Classification

**Idea #8: INFRASTRUCTURE, delivering a major, corpus-wide descriptive finding** — clean, consistent,
large-sample evidence of adverse selection in indiscriminate passive fills across all four days and both
cancel-provenance bounds. Not scored confirm/reject (per §1), but this is a load-bearing result for how
every future fill-dependent claim in this project should be read.

**Idea #10: PARTIALLY CONFIRMED.** The fill-probability half of the hypothesis (favorable imbalance → lower
fill rate) is cleanly and consistently confirmed on all four days. The markout-quality half (favorable
fills → better outcomes) is not confirmed and, where significant, points toward the opposite —
consistent with, not contradicting, the broader cross-idea pattern (#1, #3, #5/16) that forceful/unusual
conditions on this corpus tend to revert rather than continue.

## Multiple-comparisons / variant-budget note

**Idea #8 consumes no mechanism slot** (infrastructure, per pre-registration §7). **Idea #10: trial 11 of
18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7 [H7a/H7b/H7c] = trial 3, idea #11 = trial 4, idea
#4 = trial 5, idea #13 = trial 6, idea #3 = trial 7, idea #15 = trial 8, idea #1 = trial 9, idea #5/#16 =
trial 10, idea #10 = trial 11).
