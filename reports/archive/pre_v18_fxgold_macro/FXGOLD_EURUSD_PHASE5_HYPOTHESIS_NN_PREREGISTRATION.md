# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis NN Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7).
**Trial:** 40th and **final** of EUR/USD's declared 40-trial variant budget (39/40 used before this trial; **0 remaining after** — any further EUR/USD hypothesis requires the owner's own explicit authorization to raise the ceiling).
**Companion trial:** the identical construction is pre-registered simultaneously as GBP/USD's own final trial (`FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_NN_PREREGISTRATION.md`) — both are this track's very last trials on their respective pairs, tested together as the natural closing pair of this Discovery-phase round.

---

## 1. Mechanism and motivation

**JOLTS Job Openings Rate (JTSJOR)**, a genuinely distinct sub-component of the same JOLTS survey this track has already partly used (JTSQUR, Quits Rate — Hypothesis HH on EUR/USD, closed NOT SUPPORTED, wrong-signed). Quits Rate measures **worker-side** confidence (voluntary departures — workers quit more readily when they're confident about finding a new job); Job Openings Rate measures **employer-side** labor demand/tightness directly (how many unfilled positions employers are actively trying to fill) — a genuinely different informational channel within the same monthly release, not a re-test of the already-closed Quits Rate construction.

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: a rising Job Openings Rate signals a tightening labor market from the demand side — employers competing harder for scarce workers — implying less urgency for the Fed to cut rates (or more urgency to hike), predicting dollar strength via the same discount-rate channel already used for this track's own established real-economy predictor family (RSAFS, INDPRO, HOUST, UMCSENT, JTSQUR, ICSA, BOPGSTB, CFNAI). Slow-reacting participants who under-react to genuine labor-tightness signals are the structural losers once the dollar reprices.

**Data**: `data/external_macro/fred_jtsjor.csv`, downloaded this session via new `scripts/download_fred_jtsjol.py`, the same reliable public FRED CSV endpoint pattern used throughout this session's own predictor family (no API key, no new infrastructure).

## 2. Construction, fixed in advance

Reuses the already-established JTSQUR methodology (Hypothesis HH) **exactly**, only the underlying series changed:

- **Predictor**: `JTSJOR` month-over-month **level change** (not log growth, since JTSJOR is already a bounded percentage — matching JTSQUR's own convention).
- **Target**: forward monthly EUR/USD log return (resampled from the canonical M1 corpus).
- **Test**: `scipy.stats.pearsonr`.
- **Predicted sign**: **negative** (EUR/USD's own USD-per-EUR quoting convention — rising job openings → dollar strength → EUR/USD falls), matching JTSQUR's own already-established sign convention exactly.
- **Splits**: this track's own standard dev (2008-01-01 to 2021-12-31) / validation (2022-01-01 to 2024-12-31) two-gate design. No holdout used (already permanently spent on an unrelated Stage 2 test; this track's own monthly-macro-predictor family has never used it in the first place).

## 3. Decision rule

**Gate 1**: PASS requires `p < 0.05` AND correctly signed (negative). Gate 1 failure means NOT SUPPORTED regardless of Gate 2 (still reported for transparency).

**Gate 2**: PASS requires `p < 0.05` AND correctly signed (negative). Both gates must pass for SUPPORTED.

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7). **This is EUR/USD's own absolute last trial under the currently declared budget** — no follow-up variant of this construction, and no further EUR/USD hypothesis of any kind, is possible after this without the owner's own explicit authorization to raise the 40-trial ceiling.
