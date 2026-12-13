# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis MM Results

**Date:** 2026-08-23
**Status:** Tested exactly as pre-registered (`FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_MM_PREREGISTRATION.md`). **NOT SUPPORTED.**
**Trial:** 39 of GBP/USD's 40-trial variant budget (39/40 used, **1 remaining — the very last trial for this pair**).

---

## Result

**Gate 1 (development block, 2008-2021, n=4065)**: r=+0.0076, p=0.8820 — **wrong-signed** (predicted negative/mean-reversion), essentially exactly zero. **FAIL.**

**Gate 2 (validation block, 2022-2024, n=931), reported for transparency**: r=−0.2082, **p=0.0060** — correctly signed **and independently significant on its own terms**. Per the frozen two-gate rule, a later gate passing does not rescue an earlier gate's decisive failure (RESEARCH_RULES.md 0.7) — **overall NOT SUPPORTED**, disclosed exactly as specified, not reinterpreted after the fact.

## Interpretation

**This is the same dev-fail/validation-pass shape already extensively documented on this track**, most notably for USD/JPY across multiple predictor families (Hypotheses A, D, E, and others), and already independently traced to a confirmed statistical anomaly: this track's own regime-characterization diagnostic (`FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`) found the 2022-2024 window landed at the 93rd percentile for trend magnitude and 88th percentile for volatility across USD/JPY's own 17-year history — a genuinely unusual macro period where many otherwise-unrelated predictors can appear to "work" simply by coincidentally correlating with that period's own dominant, sustained dollar-strength trend, without carrying genuine regime-general predictive content.

**This is the first time this specific pattern has appeared in a genuinely new mechanism class (cross-pair relative value) rather than a single-pair-vs-external-predictor construction** — a notable extension, since the EUR/USD-vs-GBP/USD relative performance itself is substantially a function of each pair's own exposure to the same broad-dollar factor that made 2022-2024 anomalous in the first place. This is consistent with, not independent confirmation of, the already-established explanation, since the underlying driver (broad dollar strength) is the same one already implicated for USD/JPY.

**Per RESEARCH_RULES.md 0.7's discipline against re-specifying after seeing a result, no follow-up (a different development window, an extended sample, or a CPCV/regime-robustness check) is performed in this same step.** A budget-free Phase 10 CPCV diagnostic on this specific validation-block result — matching this track's own established practice for characterizing dev-fail/validation-pass patterns — is named as a legitimate, well-motivated future step, not performed here.

## A genuinely new mechanism class for this track, now closed with one data point

This is the **first and only** cross-pair relative-value/statistical-arbitrage construction tested on this track (every other hypothesis tested a single pair against an external or within-pair predictor). With this trial exhausting GBP/USD's own remaining budget, no cross-pair replication (e.g., a EUR/USD-vs-USD/JPY or GBP/USD-vs-USD/JPY variant) is possible without an owner-authorized budget increase.

## What does not change

No prior hypothesis's own disposition is affected. GBP/USD variant budget: **39 of 40 used, 1 remaining**.
