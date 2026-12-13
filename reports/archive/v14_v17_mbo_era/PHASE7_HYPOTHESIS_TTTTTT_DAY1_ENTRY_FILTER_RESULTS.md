# MNQ Phase 7 — Hypothesis TTTTTT Day-1 Entry-Filter Stop: Results

**A decisive downgrade — worse, not better, than the already-tested full-hold ATR stop. TTTTTT's own edge
genuinely resists any stop-loss protection tested so far, at any point in the holding period.**

## Preceding Discovery-phase finding (budget-free, dev block only)

Before designing this test, checked whether a pure SAME-DAY scalp (enter at the open on a "go" day, exit at
that same day's own close, no multi-day hold at all) shows a standalone edge: **it does not** — mean
+9.29pt, p=0.204, win rate 56.1% on n=437 unfiltered "go" days. The daily-level insider-flow signal's own edge
unfolds over multiple days, not a single session — a pure same-day scalp does not capture it.
(`scripts/intraday_scalp_translation_evidence_gathering.py`, budget-free.) This same Discovery pass also
measured the Maximum Adverse Excursion (MAE) from the open on "go" days: median −83pt — the frozen 85pt
day-1 stop tested below was derived directly from this figure, before this specific test was run.

## Design tested

A two-phase stop: a small (85pt), research-derived stop active ONLY on day 1 (the entry day) of TTTTTT's own
10-day hold — filtering out entries that are immediately, decisively wrong — with NO stop for days 2–10,
preserving the already-proven no-stop policy for the rest of the hold. Entry moved from TTTTTT's own original
close-based entry to the RTH open (needed to leave room for a genuine day-1 low check); the no-filter baseline
uses the identical open-based entry for a clean, apples-to-apples comparison isolating only the filter's own
effect.

## Result

| Block | Design | n | Win rate | Mean net (pt) | Sharpe-like | Max DD (pt) | Day-1 stop rate |
|---|---|---|---|---|---|---|---|
| Dev 2020-2023 | No filter | 57 | 61.4% | +86.73 | 0.148 | −4,942.25 | 0.0% |
| Dev 2020-2023 | 85pt day-1 filter | 57 | 24.6% | +9.14 | 0.028 | −4,189.00 | **66.7%** |
| Validation 2024 | No filter | 11 | 81.8% | +296.66 | 0.831 | −226.00 | 0.0% |
| Validation 2024 | 85pt day-1 filter | 11 | 36.4% | +188.82 | 0.484 | −258.00 | **63.6%** |

**The day-1 stop fires on roughly two-thirds of ALL trades** (66.7% dev, 63.6% validation) — far more than the
~50% a median-based threshold would suggest, meaning the specific trade population selected by TTTTTT's own
sequential (non-overlapping) construction has a materially worse day-1 MAE profile than the general "go day"
population the threshold was derived from. Win rate collapses (61.4%→24.6% dev; 81.8%→36.4% validation), mean
return collapses (dev −89%; validation −36%), and **max drawdown does not meaningfully improve** — in
validation it is actually slightly worse (−226→−258).

## Interpretation

This is the SECOND stop-related execution design tested for TTTTTT today, and the second decisive downgrade
(after the full-hold 1.5×ATR(20) stop, `reports/PHASE7_HYPOTHESIS_TTTTTT_ATR_STOP_DESIGN_RESULTS.md`). Both
findings point to the same underlying conclusion: **TTTTTT's own edge structure — a slow, gradual,
information-driven drift — requires tolerating substantial short-term adverse excursions, including right at
the start of the trade, not just later in the hold.** A day-1 dip of 85+ points is evidently common among
*winning* trades too, not a useful early warning sign of an eventual loser — cutting trades off at that point
destroys far more good outcomes than it protects against bad ones.

**This is a genuine, mechanism-level finding, not a failed attempt at a good idea**: TTTTTT is not well-suited
to become a scalp-style strategy, however the execution layer is redesigned, because its own edge fundamentally
depends on patience through volatility that a scalp's tight risk control cannot tolerate. This mirrors H_S's
own already-disclosed situation (RESEARCH_RULES.md 0.23) — a second multi-day MNQ mechanism now shown to resist
intraday/scalp translation, for a related but distinct reason (H_S's own translation attempt failed on
different, timing-specific grounds; TTTTTT fails specifically because its own drawdown structure carries no
early-warning signal).

## What does not change

TTTTTT's own frozen ★ SUPPORTED ★ Discovery-phase disposition (the raw daily-level correlation) is entirely
unaffected — both of today's execution-layer tests concern only downstream translation attempts. Not logged
against the variant budget (Stage 2 execution research, RESEARCH_RULES.md 0.14). **MNQ variant budget unchanged: 180
of 185 used, 5 remaining.**

## Recommended redirection

Rather than continue attempting to force TTTTTT into a scalp shape it has now twice demonstrated it resists,
the more promising path is a mechanism whose own natural timescale is ALREADY same-day — Hypothesis RRRRRR
(GEX) predicts same-day RTH range MAGNITUDE, not a multi-day drift, making it structurally more compatible
with a genuine scalp-style execution. Its own unresolved gap has always been direction, not timescale — a
materially different, more tractable problem than what TTTTTT has now shown it cannot solve.
