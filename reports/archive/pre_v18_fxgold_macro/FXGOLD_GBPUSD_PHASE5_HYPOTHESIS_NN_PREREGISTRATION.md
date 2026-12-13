# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis NN Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7).
**Trial:** 40th and **final** of GBP/USD's declared 40-trial variant budget (39/40 used before this trial; **0 remaining after** — any further GBP/USD hypothesis requires the owner's own explicit authorization to raise the ceiling).
**Companion trial:** the identical construction is pre-registered simultaneously as EUR/USD's own final trial (`FXGOLD_EURUSD_PHASE5_HYPOTHESIS_NN_PREREGISTRATION.md`) — both are this track's very last trials on their respective pairs, tested together as the natural closing pair of this Discovery-phase round.

---

## 1. Mechanism and motivation

**JOLTS Job Openings Rate (JTSJOR)**, a genuinely distinct sub-component of the same JOLTS survey this track has already partly used (JTSQUR, Quits Rate — Hypothesis HH on EUR/USD, closed NOT SUPPORTED, wrong-signed; never previously tested on GBP/USD). Quits Rate measures **worker-side** confidence; Job Openings Rate measures **employer-side** labor demand/tightness directly — a genuinely different informational channel within the same monthly release.

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: identical to EUR/USD's own companion trial — a rising Job Openings Rate signals tightening labor demand, implying less urgency for the Fed to cut rates, predicting dollar strength via the same discount-rate channel already established for this track's own real-economy predictor family.

**Data**: `data/external_macro/fred_jtsjor.csv`, downloaded this session via new `scripts/download_fred_jtsjol.py` (shared with the EUR/USD companion trial, no duplicate download).

## 2. Construction, fixed in advance

Identical to EUR/USD's own companion trial in every respect except the target pair:

- **Predictor**: `JTSJOR` month-over-month level change.
- **Target**: forward monthly GBP/USD log return.
- **Test**: `scipy.stats.pearsonr`.
- **Predicted sign**: **negative** (GBP/USD's own USD-per-GBP quoting convention matches EUR/USD's own).
- **Splits**: dev 2008-01-01 to 2021-12-31 / validation 2022-01-01 to 2024-12-31, this track's own standard two-gate design. No holdout used (already permanently spent).

## 3. Decision rule

**Gate 1**: PASS requires `p < 0.05` AND correctly signed (negative). Gate 1 failure means NOT SUPPORTED regardless of Gate 2 (still reported for transparency).

**Gate 2**: PASS requires `p < 0.05` AND correctly signed (negative). Both gates must pass for SUPPORTED.

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7). **This is GBP/USD's own absolute last trial under the currently declared budget** — no follow-up variant, and no further GBP/USD hypothesis of any kind, is possible after this without the owner's own explicit authorization to raise the 40-trial ceiling. **With this trial, every currently-declared trial across all three FX pairs on this track (USD/JPY, EUR/USD, GBP/USD) will have been used.**
