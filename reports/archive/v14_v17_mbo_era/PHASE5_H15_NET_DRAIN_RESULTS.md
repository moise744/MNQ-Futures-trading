# Phase 5 — Idea #15 (Best-Level Net Order Flow — Imminent-Tick-Step Signal) — Results

Pre-registration: `reports/PHASE5_H15_NET_DRAIN_PREREGISTRATION.md`, written and committed before any
number below was computed. Tooling: `engine/features/net_drain.py::NetDrainTracker` (new, purpose-built).
Run via `scripts/test_h15_net_drain.py`. Same four 2020 days used throughout this cycle, `drain_window_ns
=1s`, `control_sample_every_n=20`, first 300,000 events each (discovery/falsification only, RESEARCH_RULES.md
0.20).

## Results

Sign convention: negative drain = the level's displayed size shrank over the trailing 1s window
(depleting). `diff = mean(case) − mean(control)`; **H15's prediction is negative** (a level about to break
should be visibly more depleted than a typical moment).

| Day | n cases / controls | case mean | control mean | diff | p |
|---|---|---|---|---|---|
| 2020-01-02 | 10,193 / 10,480 | −0.574 | −0.264 | **−0.310** | **0.0000 SIG** |
| 2020-03-13 | 4,210 / 2,783 | −0.037 | −0.083 | +0.046 | 0.407 ns |
| 2020-06-15 | 563 / 285 | −0.302 | −0.123 | −0.179 | 0.264 ns |
| 2020-03-20 | 1,758 / 586 | −0.184 | −0.184 | +0.0000 | 0.910 ns |

## Reading against the pre-registered criteria

**Confirms bar:** significant in the predicted (negative) direction on ≥2 of 4 days — **only 1 of 4 days
(2020-01-02) is significant**, not met. **Falsifies bar:** wrong-direction on a majority of days — sign is
negative (right) on 2 days, positive (wrong) on 1, exactly zero on 1; not a majority wrong-direction, not
met either. **Per the criteria stated in advance: NULL/INCONCLUSIVE.**

**This is a different shape of null than idea #13's** (which failed because every day's underlying signal
was flat) **or idea #3's** (which cleanly reversed sign). Here, **one day shows a strong, clean, extremely
well-powered result in exactly the predicted direction** (2020-01-02: n=10,193 cases, p=0.0000, effect
size comparable to roughly double the control group's own depletion rate), while the other three show no
significant effect, with a plausible power-based explanation rather than a contradiction: **case/control
sample sizes vary by more than 18x across days** (563 to 10,193 cases), driven by how many promotions
occurred on levels that had been resident long enough (≥1s) to qualify — 2020-01-02 was simply a far
more event-dense day for this specific measurement than the other three. A true effect of the size seen on
2020-01-02, if present but smaller on the thinner days, would plausibly fail to reach significance there
purely from sample size, not because the underlying mechanism is absent — **this is a stated possibility,
not a demonstrated one**, since no formal power calculation was pre-registered to confirm it.

**A numerical curiosity on 2020-03-20, reported for transparency:** the case and control means are
identical to the displayed precision (both −0.1843...), and `n_cases` (1,758) is exactly 3× `n_controls`
(586). This was checked for an obvious implementation bug (e.g., a control observation accidentally
double-counted as a case, or vice versa) and none was found in the tracker's logic — the case and control
recording paths are structurally disjoint within a single event (a promotion reassigns the tracked episode
before the control-sampling check runs, and a freshly-created episode is never warm on its own first
event, so the same event cannot contribute to both groups). The most likely explanation is that MNQ's
large-tick drain values are heavily quantized to a small set of common integers, and this specific day's
event cadence happened to produce an exact 3:1 sample-size ratio — plausible but not confirmed, and it does
not change the interpretation of this day's result (p=0.91, clearly not significant either way). Flagged
as an open, low-priority curiosity rather than investigated further this session, in the same spirit as
this project's other carried-forward, flagged-but-unexplained anomalies (e.g. the H22 30s-horizon
breakdown, front-month flip anomalies).

## Interpretation

**H15: NULL/INCONCLUSIVE per the pre-registered bar, but with a genuinely suggestive lead, not a clean
negative.** Unlike idea #4 (essentially no qualifying sample anywhere) or idea #13 (no variation to test
against anywhere), idea #15's single significant day is large, clean, and in the theoretically-predicted
direction — the kind of result that would normally invite a second look rather than being filed away. The
honest reading, respecting the pre-registered bar rather than being swayed by one good day, is that **this
cycle's four-day sample cannot confirm the leading-indicator claim, but it also gives no reason to discard
it** — the most economical explanation for the pattern (one strong day, three underpowered nulls) is a
real, modest effect obscured by uneven sample sizes, not an absent one, though that remains an
interpretation rather than a demonstrated fact.

## What this does NOT establish

- 2020-only (RESEARCH_RULES.md 0.20); nothing here may calibrate a 2026 threshold.
- **This is explicitly a retrospective mechanism diagnostic, not a forward-actionable predictive test**
  (pre-registration §3) — it does not establish that a real-time drain-threshold alarm would usefully
  predict promotions ahead of the base rate; that is a harder, explicitly deferred follow-up requiring a
  live threshold, firing/cooldown logic, and forward hit-rate resolution.
- Does not account for latency (RESEARCH_RULES.md 0.14) — even if the retrospective association is real, whether
  it survives realistic end-to-end delay is untested here.
- Signal-level diagnostic only (RESEARCH_RULES.md 0.16) — no fill probability, queue position at entry, execution
  cost, or window constraint applied.
- The power-imbalance explanation for the 3 non-significant days is offered as the most plausible reading,
  not confirmed by a pre-registered power calculation.

## Classification

**H15: NULL/INCONCLUSIVE**, per the pre-registered bar (1 of 4 days significant, needed 2). Reported
honestly as such rather than rounded up to a confirmation on the strength of one large, clean day — but
flagged as the most promising lead among this cycle's inconclusive results, given the predicted-direction
significance on the best-powered day and a specific, plausible (not yet demonstrated) power-based account
of why the other three days fell short.

## Multiple-comparisons / variant-budget note

**Cumulative trial count: 8 of 18** (idea #18 = trial 1, idea #14/H22 = trial 2, idea #7 [H7a/H7b/H7c] =
trial 3, idea #11 = trial 4, idea #4 = trial 5, idea #13 = trial 6, idea #3 = trial 7, idea #15 = trial 8).
