# Phase 10 — Combinatorial Purged Cross-Validation (CPCV) on Hypothesis S

**Not a new hypothesis test, not a variant search.** RESEARCH_RULES.md §0.5/§0.8 name CPCV as a supplementary
validation upgrade whose purpose here is specifically to *reduce estimate variance for a single already-frozen
strategy across a distribution of purged paths* — not the classic AFML "PBO" use case of ranking many competing
variants by in-sample performance (H_S's *signal* has no tunable parameters left; its construction was frozen
at pre-registration). The question this answers: **is H_S's point estimate (+84.96 pts, p=0.0044, pooled
2020-2023) a stable property of the data, or an artifact of how that one specific four-year window happened to
be pooled?**

**⚠ Note added 2026-08-14**: this doc's own framing above ("H_S has no tunable parameters left") is accurate for
the signal but was found, on later re-reading, to describe the *stop design* choice (naive vs. ATR) imprecisely
— that WAS a genuine two-way comparison decided by picking the historically better performer, exactly the
classic PBO use case this section says doesn't apply. That specific gap has since been filled:
`reports/PHASE10_HYPOTHESIS_S_STOP_DESIGN_PBO.md` — PBO=0.0286, a clean, reassuring result confirming the
ATR-over-naive choice is robust, not overfit.

## Method

The 171 effective (already non-overlapping) bets were split into 8 contiguous chronological groups (~6 months
each). All C(8,2)=28 combinatorial "2-group test paths" were generated; for each, any bet whose 5-day label
window would cross from an included group into an excluded adjacent group was purged (the same overlap-leakage
principle `engine/features/purged_cv.py` already applies at annual boundaries, applied here at each of the 8
group boundaries). Each path's mean return and significance were computed independently via block-bootstrap.

## Result: the point estimate is stable

| | Value |
|---|---|
| Mean of the 28 path means | +84.37 pts (original pooled estimate: +84.96 pts) |
| Std of path means | 52.10 pts |
| Min / Max path mean | −10.98 / +170.24 pts |
| Fraction of paths with positive mean | 89.3% (25/28) |
| Fraction individually significant (p<0.05) | 42.9% (12/28) |

**The distribution is centered almost exactly on the original pooled estimate** — this is a meaningfully
different, more informative check than re-confirming significance: it shows the effect is not an artifact of
how 2020-2023 happened to be pooled together, since resampling the same underlying data into 28 different
combinatorial partitions reproduces essentially the same central tendency. The 42.9% individual-significance
figure is not alarming on its own — each path has roughly a quarter of the pooled sample's bets (35-47 vs.
171), and requiring every quarter-sized subsample to independently clear significance would be an unreasonably
high bar unrelated to whether the underlying effect is real.

## A sharper, independently-corroborating finding: the 2022 weakness is really H1 2022

**Every single negative-mean path shares exactly one thing: all three (paths (1,4), (4,5), (4,7)) include
group 4.** Group 4 spans **2021-12-29 to 2022-06-22** — the first half of 2022. Paths built from group 5 (H2
2022, 2022-06-28 to 2022-12-22) alongside other groups are consistently positive and often significant (e.g.
(5,6)=+120.10 pts, p=0.016; (3,5)=+105.96 pts, p=0.025).

This **independently corroborates** Phase 6's finding (`PHASE6_HYPOTHESIS_S_REGIME_CONDITIONING.md`, which used
full-calendar-year buckets and found 2022 the one weak year) through a completely different methodology
(combinatorial chronological partitioning rather than trend-regime conditioning) — and **sharpens** it: the
weakness is not "2022" broadly, it is specifically concentrated in the first half of the year. Phase 6 already
ruled out simple directional trend-regime as the explanation; this narrower dating is new information that
could inform a future, more targeted investigation (e.g., what specifically was different about H1 2022 —
volatility regime, a specific macro episode — that a trend-sign check wouldn't have isolated), not pursued
further here.

## Disposition

Diagnostic, not logged against the variant budget. This adds genuine confidence in H_S's stability (point
estimate reproduces closely across 28 independent combinatorial resamplings) while sharpening, not resolving,
its one known weak point. Combined with the earlier Phase 6/7/8 work, H_S's evidentiary picture is now: a
stable, well-localized effect outside one specific ~6-month window, surviving costs, with two engineered stop
designs and one informal but directionally-supportive external (TradingView) check. Still not validated against
the 2025 holdout, still not assembled into a single finally-frozen strategy (the stop-design choice remains
open per `PHASE8_HYPOTHESIS_S_ATR_STOP_COMPARISON.md`).
