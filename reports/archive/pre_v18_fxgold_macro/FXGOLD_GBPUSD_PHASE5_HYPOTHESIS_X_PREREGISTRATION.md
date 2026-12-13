# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis X Pre-Registration: Monthly Pivot "Magnet" Effect

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 24 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the third and final leg of the monthly-pivot-magnet replication

USD/JPY Hypothesis Y and EUR/USD Hypothesis X both tested the calendar-anchored monthly-pivot "magnet" effect
(a genuinely new mechanism class for this track — a price LEVEL, not a macro predictor or a pure calendar
classification) and both found no support: USD/JPY-Y wrong-signed on development then essentially exactly
zero on validation; EUR/USD-X correctly signed on both gates but far short of significance throughout. This
hypothesis completes the 3-pair replication on GBP/USD — a genuinely new pair-level test, not a re-
specification of either already-closed result (RESEARCH_RULES.md 0.19), using zero new data.

Sourced from the same Kathy Lien Research Foundation seed #158 (`FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`
§2ab, Rob Booker's "Monthly Pivot Point" system). Per RESEARCH_RULES.md 0.12/0.15, rank-6 only, tested fresh on this
project's own independently-verified GBP/USD data.

## 2. Mechanism, named participant, and sign

**Mechanism**: identical disclosure standard as USD/JPY-Y and EUR/USD-X — a plausible, informal order-flow-
concentration story, not independently verifiable with this project's own data (no consolidated order book for
this OTC instrument).

**Named participant**: not directly verifiable — an explicit, disclosed departure from RESEARCH_RULES.md 0.6's full
standard, matching the prior two legs' own disclosure.

**Sign, stated in advance**: **positive** — matching both prior legs' own convention. The magnet mechanism is
quoting-convention-agnostic (§2 of USD/JPY-Y and EUR/USD-X's own pre-registrations): `pivot[m] −
prior_month_close[m]` is predicted to correlate positively with that month's own forward return regardless of
which currency the pair quotes per unit of USD.

## 3. Construction — frozen, identical to the prior two legs

For calendar month `m`, using the resampled monthly OHLC series (`engine/fx_corpus.py`'s own `resample(df,
"MS")`, applied to the canonical M1 corpus, per RESEARCH_RULES.md 0.3):

- **Monthly pivot**: `pivot[m] = (high[m-1] + low[m-1] + close[m-1]) / 3`.
- **Predictor**: `distance[m] = pivot[m] − close[m-1]`.
- **Target**: `fwd_ret[m] = ln(close[m]) − ln(close[m-1])`.

**Statistical tool**: Pearson correlation, identical to the prior two legs' own construction — reused
deliberately (RESEARCH_RULES.md 0.11).

## 4. Sample period and split — identical to the prior two legs, not re-chosen

Development block: 2008-01 to 2021-12 (168 calendar months). Validation block: 2022-01 to 2024-12 (36 calendar
months). Holdout: 2025-01 to present, reserved, untouched. **Disclosed in advance**: a genuinely small sample
relative to every daily-resolution hypothesis on this track, matching the prior two legs' own disclosure.

## 5. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed positive. Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2), with the same small-sample caveat applied.

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_X_monthly_pivot_magnet"`, phase 5, trial 24 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing, and no
claim about the seed's own separate "~85% same-month touch rate" (untested here, a distinct future candidate).
RESEARCH_RULES.md 0.7's staleness gate applies with particular force to any widely-known, easily-computed technical
level.
