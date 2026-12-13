# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis LL Results

**Date:** 2026-08-23
**Status:** Tested exactly as pre-registered (`FXGOLD_EURUSD_PHASE5_HYPOTHESIS_LL_PREREGISTRATION.md`). **NOT SUPPORTED.**
**Trial:** 38 of EUR/USD's 40-trial variant budget (38/40 used, 2 remaining).

---

## Result

**Gate 1 (development block, 2008-2021, n=166 months)**: r=−0.0541, p=0.4886 — **wrong-signed** (predicted positive), not significant. **FAIL.**

**Gate 2 (validation block, 2022-2024, n=34 months), reported for transparency**: r=+0.1498, p=0.3979 — correctly signed but weak, not significant. **FAIL** (moot, since Gate 1 already failed, but disclosed per this track's own standard convention).

**Decision: NOT SUPPORTED.** A clean, unremarkable null — neither gate shows anything resembling a genuine near-miss.

## Interpretation

Monthly own-return time-series momentum does not describe EUR/USD's own behavior over 2008-2021, and while the validation block leans correctly-signed, it is far too weak to be treated as informative. Combined with the already-closed GBP/USD Hypothesis KK (weekly own-return momentum, also NOT SUPPORTED, wrong-signed on both gates), **no within-instrument momentum construction tested on this track so far — at either the weekly or the monthly horizon, on either pair tested — shows a real effect.** This is consistent with the broader FX-microstructure literature's own finding that short-to-medium-horizon currency returns more often show reversal (or no detectable serial dependence) than momentum, in contrast to the cross-asset time-series-momentum literature's own more commonly-cited equity/commodity/bond results.

**Cross-pair replication on GBP/USD is deliberately NOT pursued this round** — matching this track's own established budget-conservation precedent (e.g. USD/JPY Hypothesis KK/Industrial Production, EUR/USD Hypothesis HH/JOLTS): a weak, unremarkable result on both gates, with no genuine near-miss anywhere, does not justify spending GBP/USD's own now-scarce remaining budget (3 of 40 remaining) to replicate it (RESEARCH_RULES.md 0.21).

## What does not change

No prior hypothesis's own disposition is affected. This closes the within-instrument-momentum family (weekly and monthly, both tested) as a thoroughly-explored, consistently null mechanism type for this track. EUR/USD variant budget: 38 of 40 used, 2 remaining.
