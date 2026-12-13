# XAU/USD Phase 6 — Stage 2 Exploration: Does H52's Own Joint Magnitude Forecast Translate Into a Direction-Agnostic OCO Bracket?

**Status: budget-free (RESEARCH_RULES.md 0.14/0.20). NOT a new hypothesis test. NOT logged against the XAU/USD
variant budget (60/65 used, unaffected). No frozen hypothesis is modified, re-tested, or reopened here.**

## Why this was checked

With 5 of 65 trials remaining and every attempted directional/cross-asset Discovery-phase candidate this
session coming back null or a near-miss, this checks whether H52's own validated joint forecast (GVZ +
gold's own trailing range → forward realized range, ★ SUPPORTED ★) can instead be turned into a
direction-agnostic execution structure — an OCO bracket sized by the day's own predicted range, whichever
side triggers first becomes the position — mirroring a construction already extensively tried (and largely
unsuccessful) on the MNQ track. Checked for free before considering whether any formal variant would be
worth one of the now-scarce remaining trials.

## Construction

Reference = that day's own RTH-equivalent open (the daily bar's own first-minute open); bracket half-width
W = 0.5 × H52's own already-fitted predicted range for that day (reusing H52's own frozen dev-block model,
not refit); OCO stop orders at reference ± W, whichever triggers first (by genuine 1-minute-bar scan, in
time order) becomes the position; stop = back at reference; target = entry ± 2W in the trade's own
direction; time exit at the day's own close if neither is reached. **A real, caught-and-fixed methodological
error, disclosed rather than silently corrected**: the first attempt at this check used only daily OHLC
(open/high/low/close) to determine whether the stop or target was hit first, and produced a nonsensical
100%-stop-rate, 0%-win-rate result — daily bars cannot tell which of two intraday levels was touched first,
and a naive check ordering "was the stop level touched" before "was the target touched" is systematically
biased toward finding the stop first, since a day's own low very often dips toward its own open regardless
of what happened earlier in the session. **Corrected by using genuine 1-minute intrabar sequencing** (the
same M1 corpus already used throughout this track) for the actual stop/target ordering, while still using
the daily-resolution H52 forecast for entry timing and bracket sizing — a legitimate mixed-timeframe design,
since the magnitude forecast is inherently daily but execution can and should use the finer data available.

## Result (in-sample, on H52's own dev block, 2008-06-03 → 2018-12-31 — explicitly NOT an out-of-sample test)

- **Trigger rate**: 1,706 of 2,130 days (80.1%) saw the bracket triggered.
- **Exit breakdown**: day-close 921 (54.0%), stop 568 (33.3%), target 217 (12.7%).
- **Mean net return** (approximate round-trip cost, 2× mean entry spread): **−0.5145pt, win rate 43.1%**, a
  naive t-test p=0.0172 — **statistically significant, but in the WRONG (losing) direction.**

## Interpretation

**This specific translation does not show promise on XAU/USD — if anything, it is actively negative, not
merely null**, checked even in-sample (the most favorable, most overfitting-prone setting, since this is the
exact data H52's own model was fit on) rather than out-of-sample. This closely mirrors the MNQ track's own
extensive, largely unsuccessful experience translating its own validated magnitude forecasts (VIX, overnight
range, overnight volume) into direction-agnostic OCO-bracket structures — multiple R:R ratios and
volatility-conditioning cuts were tried there, none showed a genuine, executable edge. The parallel finding
here, on a structurally different (OTC, continuously-traded) instrument, reinforces rather than merely
repeats that lesson: a validated magnitude forecast does not automatically imply a profitable direction-
agnostic execution structure, and the reasons are likely structural (a symmetric bracket implicitly bets
that *some* directional move will occur reliably enough to reach one side before round-tripping back through
the other, which a pure magnitude/range forecast says nothing about).

**This is disclosed honestly as a negative finding, not chased with a different R:R ratio, half-width
fraction, or reference price in this same exploration** (RESEARCH_RULES.md 0.7/0.21) — doing so would risk exactly
the kind of informal parameter search this project's own standards exist to prevent, especially given this
was already checked in-sample and still came back decisively negative.

## What does not change

H52's own frozen SUPPORTED disposition (a magnitude-forecasting finding) is entirely unaffected — this
explored only whether a *specific execution translation* of that forecast works, not whether the forecast
itself is real (it is, per H52's own independently-validated dev/validation gates). No trial is spent. XAU/USD
variant budget remains 60 of 65 used, 5 remaining.

## Standing conclusion for this track's own magnitude-to-strategy translation question

Between this result and the MNQ track's own extensive prior experience, the honest, cross-track pattern is now
fairly clear: **a validated forward-range/magnitude forecast, on its own, does not appear to translate
directly into a profitable direction-agnostic bracket structure on either instrument tested so far.**
Converting magnitude-forecasting research into an actual tradable strategy likely requires either a genuine
directional signal to pair with it (still not found on this track beyond H2's own sub-cost family), or a
fundamentally different execution design not yet attempted on either track (e.g., a genuine options/volatility
instrument, named but not pursued for XAU/USD per the earlier GLD-flow and magnitude-thread discussions this
session).
