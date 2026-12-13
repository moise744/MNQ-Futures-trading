# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis X Pre-Registration: Monthly Pivot "Magnet" Effect

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 24 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a direct cross-pair replication of USD/JPY Hypothesis Y

USD/JPY Hypothesis Y tested a calendar-anchored monthly-pivot "magnet" effect (a genuinely new mechanism class
for this track — a price LEVEL, not a macro predictor or a pure calendar classification) and found an
essentially exact-zero clean null on both gates (dev r=−0.0111, p=0.8872; validation r=+0.0095, p=0.9566).
This hypothesis replicates that identical construction on EUR/USD — a genuinely new pair-level test, not a
re-specification of the already-closed USD/JPY result (RESEARCH_RULES.md 0.19), using zero new data (resampled from
the canonical M1 corpus).

Sourced from the same Kathy Lien Research Foundation seed #158 (`FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`
§2ab, Rob Booker's "Monthly Pivot Point" system). Per RESEARCH_RULES.md 0.12/0.15, rank-6 only, tested fresh on this
project's own independently-verified EUR/USD data.

## 2. Mechanism, named participant, and sign

**Mechanism**: identical disclosure standard as USD/JPY-Y — a plausible, informal order-flow-concentration
story (widely-known reference level attracting orders), not independently verifiable with this project's own
data (no consolidated order book exists for this OTC instrument).

**Named participant**: not directly verifiable — an explicit, disclosed departure from RESEARCH_RULES.md 0.6's full
standard, matching USD/JPY-Y's own disclosure.

**Sign, stated in advance**: **positive** — this "magnet" mechanism is instrument-agnostic in its own stated
logic (a pull toward a computed reference level), with no quoting-convention-driven reason to expect the sign
to differ from USD/JPY-Y's own prediction. Unlike the macro-predictor and calendar-classification families
(where a currency-strength driver produces mechanically opposite signs depending on quoting convention), a
pure price-magnet effect predicts the SAME sign — positive — for every pair: `pivot[m] − prior_month_close[m]`
correlates positively with that month's own forward return, regardless of whether the pair is quoted
JPY-per-USD or USD-per-EUR.

## 3. Construction — frozen, identical to USD/JPY-Y

For calendar month `m`, using the resampled monthly OHLC series (`engine/fx_corpus.py`'s own `resample(df,
"MS")`, applied to the canonical M1 corpus, per RESEARCH_RULES.md 0.3):

- **Monthly pivot**: `pivot[m] = (high[m-1] + low[m-1] + close[m-1]) / 3`.
- **Predictor**: `distance[m] = pivot[m] − close[m-1]`.
- **Target**: `fwd_ret[m] = ln(close[m]) − ln(close[m-1])`.

**Statistical tool**: Pearson correlation between `distance[m]` and `fwd_ret[m]`, identical to USD/JPY-Y's own
construction — reused deliberately (RESEARCH_RULES.md 0.11).

## 4. Sample period and split — identical to USD/JPY-Y, not re-chosen

Development block: 2008-01 to 2021-12 (168 calendar months). Validation block: 2022-01 to 2024-12 (36 calendar
months). Holdout: 2025-01 to present, reserved, untouched. **Disclosed in advance**: a genuinely small sample
relative to every daily-resolution hypothesis on this track, matching USD/JPY-Y's own disclosure.

## 5. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed positive. Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2), with the same small-sample caveat applied.

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_X_monthly_pivot_magnet"`, phase 5, trial 24 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing, and no
claim about the seed's own separate "~85% same-month touch rate" (untested here, a distinct future candidate).
RESEARCH_RULES.md 0.7's staleness gate applies with particular force to any widely-known, easily-computed technical
level.
