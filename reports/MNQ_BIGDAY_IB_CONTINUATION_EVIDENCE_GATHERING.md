# MNQ Big-Day Initial-Balance Continuation — Track B Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.235)
**Status:** Track B (owner-directed 2026-09-08). Budget-free Discovery-phase screen, no variant budget consumed.

## 1. Motivation

A genuinely new combination, independent of both frozen candidates: condition an Initial-Balance continuation bet on an already-validated Question-A magnitude classifier (activity-clustering-ratio, v22.1) flagging "today is likely to be a big-range day," targeting the FULL session remainder (10:30–16:00 ET) rather than a short window, specifically to try to capture larger magnitude on days already forecast to be unusual.

**Mechanism, named loser, both tested equally**: TREND-DAY (a big-range day's own IB direction reflects genuine, still-unfolding participation continuing through the session) vs. REVERSAL (an early overreaction in a thin opening window mean-reverts as broader participation arrives).

## 2. Construction

`scripts/mnq_bigday_ib_continuation_evidence_gathering.py`. Clustering-ratio (v22.1's own causal construction, reused verbatim) read at the IB's own close (10:30 ET); "big-day" = top tercile of a trailing 60-day distribution. IB = first 60 minutes' own net direction. Forward target = the remainder-of-session return, signed onto the IB's own direction, on big-days vs. normal days separately.

## 3. Result — weak, sign-consistent, not significant, and the magnitude flag itself did not differentiate as intended

| Block | Group | n | mean | p | Mean \|remainder return\| |
|---|---|---|---|---|---|
| Development | Big-day | 274 | +0.000165 | 0.6487 | 0.006508 |
| Development | Normal day | 440 | +0.000216 | 0.6607 | 0.006464 |
| Validation | Big-day | 266 | +0.000671 | 0.1247 | 0.004986 |
| Validation | Normal day | 507 | +0.000500 | 0.1240 | 0.005090 |

All 4 cells lean the same direction (trend-day/continuation), but none reaches significance. **Critically, the "big-day" classification did not actually produce a larger mean |remainder return| than normal days in either block** (0.0065 vs 0.0065 dev; 0.0050 vs 0.0051 validation) — the clustering-ratio reading at the IB's own close does not clearly forecast a bigger REMAINDER-of-session move specifically, plausibly because a genuinely bursty first 60 minutes already consumes much of that day's own range, leaving the remainder no larger than an ordinary day's own remainder. This is a design-level finding about this specific operationalization, not necessarily a failure of the underlying magnitude classifier (which remains validated for forecasting FULL-DAY forward realized volatility, not specifically the post-IB remainder).

## 4. Classification

**NULL.** No significant cell in either block, and the magnitude-conditioning premise itself did not hold as operationalized here.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout.
