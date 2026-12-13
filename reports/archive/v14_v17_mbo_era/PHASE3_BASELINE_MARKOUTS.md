# Phase 3 — Baseline Post-Fill Markouts

Result of `scripts/compute_baseline_markouts.py` (launched in a prior session, completed this session).
Treats every real FILL against each day's dominant outright contract as a hypothetical passive fill of
our own and measures the markout (`engine/features/markout.py`) at five horizons. This is the
**market-wide baseline** every future mechanism-specific hypothesis's own markout must be compared
against (Phase 5 Step 4: "Compare against baseline"), and is itself the answer to part of Phase 4 Q4
("do candidate mechanisms survive realistic passive fills -- specifically, are post-fill markouts
positive?") at the market-wide level, before any specific mechanism is layered on top.

## Results (first 500,000 events of each day, calm/stress/recent)

| Day | Dominant | Horizon | n | mean | median | stdev | share favorable |
|---|---|---|---|---|---|---|---|
| 2020-01-02 (calm) | MNQH0 | 100ms | 18,889 | +0.0593 | +0.0000 | 1.776 | 44.6% |
| | | 500ms | 18,889 | +0.0589 | +0.0000 | 1.783 | 48.1% |
| | | 1s | 18,888 | +0.0591 | +0.0000 | 1.789 | 48.9% |
| | | 5s | 18,885 | +0.0544 | -0.0000 | 1.832 | 49.4% |
| | | 30s | 18,852 | +0.0659 | +0.1250 | 2.018 | 51.0% |
| 2020-03-13 (stress) | MNQM0 | 100ms | 37,920 | +0.1854 | +0.2500 | 3.198 | 61.4% |
| | | 500ms | 37,920 | +0.1813 | +0.2500 | 3.321 | 59.0% |
| | | 1s | 37,920 | +0.1597 | +0.2500 | 3.432 | 56.5% |
| | | 5s | 37,916 | +0.0569 | +0.1250 | 4.265 | 51.3% |
| | | 30s | 37,836 | +0.0313 | -0.1250 | 7.416 | 49.1% |
| 2026-01-02 (recent) | MNQH6 | 100ms | 22,652 | +0.1635 | +0.2500 | 1.073 | 61.2% |
| | | 500ms | 22,651 | +0.1598 | +0.2500 | 1.144 | 59.3% |
| | | 1s | 22,649 | +0.1593 | +0.2500 | 1.209 | 57.6% |
| | | 5s | 22,582 | +0.1782 | +0.2500 | 1.571 | 54.4% |
| | | 30s | 22,371 | +0.1664 | +0.1250 | 2.755 | 51.8% |

(sign convention: positive = favorable to whichever side got filled, per `MarkoutTracker`'s
documentation; markouts in index points, MNQ tick = 0.25 points.)

## Interpretation

**Every day, every horizon shows a positive mean markout.** Read naively this would look like "passive
liquidity provision on MNQ has positive average edge, unconditionally" -- that is almost certainly the
wrong reading, and the data itself explains why: **the medians land on exact multiples of the 0.25-point
tick (0.0000, 0.1250, 0.2500) far too consistently to be continuous price drift.** This is the classic,
well-understood **bid-ask-bounce / realized-spread effect**, not a genuine informational edge: a resting
order sits at (or near) the bid or ask, which is structurally offset from *mid* by roughly half the
spread; measuring markout against mid at any horizon therefore has a built-in positive bias of
approximately half a tick, purely from the choice of reference price, before any real price movement
happens at all. The hypothesis register's own methodology section anticipates exactly this decomposition
(H16 / Section 6.1): *"Fade P&L decomposition: realized spread captured (transitory) - adverse selection
(effective - realized spread = permanent impact) - explicit costs."* What's being measured here is
predominantly the **realized-spread** term -- the compensation liquidity providers earn for supplying
immediacy on a large-tick instrument -- not a validated finding that resting orders have no adverse
selection. This is *consistent with*, not contradictory to, MNQ's large-tick character emphasized
throughout the hypothesis register (heavy bid-ask bounce, deep top-of-book).

**This baseline is still useful, and is exactly what 0.7.1/Phase 5 Step 4 ask for**: any specific
mechanism's markout must be judged *relative to* this market-wide realized-spread baseline, not against
zero. A mechanism whose markout is no better than this baseline has found nothing beyond ordinary
liquidity-provision compensation; only a markout that *exceeds* it (or, more informatively, a markout
computed the same way — against the same-side quote rather than mid, isolating the effect from raw
spread capture — see "what this does not yet establish" below) is evidence of a genuine, mechanism-specific
edge.

**Two real, regime-dependent patterns worth flagging (not yet explained by any tested hypothesis):**

1. **The calm day (2020-01-02) is close to a coin-flip at every horizon** (44.6%-51.0% favorable,
   near 50%), while both the stress day and the 2026 day show a much stronger short-horizon skew
   (56-61% favorable at 100ms). Plausible read: wider effective spreads and/or more one-sided flow in
   higher-activity regimes mean the realized-spread component captured by a passive fill is larger *and*
   more consistently favorable in the short run than on a quiet day -- untested as a hypothesis, flagged
   for Phase 6 ("find the conditions").
2. **On the stress day specifically, favorability decays sharply and reverses by 30s**: mean markout
   shrinks from +0.185 (100ms) to +0.031 (30s), and share-favorable crosses *below* 50% (49.1%) at 30s --
   meaning by then the *majority* of that day's passive fills were adverse. This decay-then-reversal
   shape is qualitatively the kind of pattern the R(h) propagator-decay estimator (`engine/features/
   regime.py`) is built to characterize directly and rigorously; this diagnostic only shows it exists in
   the aggregate baseline, not what drives it.

## What this does not yet establish

- **Not conditioned on any mechanism.** This is the unconditional, market-wide baseline across every
  real fill on the dominant contract -- it says nothing yet about any specific hypothesis in the
  register.
- **Not decomposed into realized-spread vs. adverse-selection components.** The interpretation above
  (mostly realized spread) is a reasoned inference from the tick-quantized medians and the
  bid-ask-bounce mechanism, not a direct measurement -- a cleaner decomposition would compare markout
  against the *same-side quote just before the fill* as well as against mid, which `MarkoutTracker`
  doesn't currently do (a natural extension if this distinction becomes load-bearing for a specific
  mechanism later).
- **Idealized fill assumption, stated once and worth repeating:** this baseline uses every fill that
  *actually happened* to real market participants, not a simulated queue-position-and-fill-probability
  model of our own hypothetical resting order (that is 0.7's full passive-execution-realism requirement,
  not yet built). It answers "if you get filled passively at some real price, what's the typical
  subsequent markout," not "what's the expected return of posting a resting order at a chosen level with
  realistic fill probability" -- a related but distinct, and harder, question for a later phase.
- **2020 vs. 2026 corpus-limit reminder:** per RESEARCH_RULES.md 0.20, the 2020-01-02 and 2020-03-13 numbers
  above are discovery/falsification-only findings; only the 2026-01-02 number sits in the development
  block and may ever inform calibration.
