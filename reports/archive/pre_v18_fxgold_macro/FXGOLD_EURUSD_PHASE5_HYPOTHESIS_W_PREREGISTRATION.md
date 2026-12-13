# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis W Pre-Registration: US Presidential Election-Year Seasonality

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 23 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a direct cross-pair replication of USD/JPY Hypothesis X

USD/JPY Hypothesis X tested US-presidential-election-year seasonality (year-identity, a third calendar
dimension distinct from month-identity and day-of-month-position) and found a clean, decisive null on both
gates (dev wrong-signed p=0.3908; validation correctly-signed-but-zero p=0.9724). This hypothesis replicates
that identical construction on EUR/USD — a genuinely new pair-level test, not a re-specification of the
already-closed USD/JPY result (RESEARCH_RULES.md 0.19), using the same fixed historical fact (US presidential election
years) and zero new data.

Sourced from the same Kathy Lien Research Foundation seed #88 (`FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`
§2j): "the dollar rallied in 9 of 11 [presidential] election years." Per RESEARCH_RULES.md 0.12/0.15, rank-6 only,
tested fresh on this project's own independently-verified EUR/USD data.

## 2. Mechanism, named participant, and sign

**Mechanism**: identical disclosure standard as USD/JPY-X — no single decisive causal story is offered.
Plausible candidate explanations (reduced pre-election policy-uncertainty resolution, fiscal/campaign-spending
demand effects, or a purely statistical small-sample artifact) remain unresolved and unranked.

**Named participant**: none — an explicit, disclosed departure from RESEARCH_RULES.md 0.6's usual standard, matching
Hypotheses E, M, and X's own disclosure.

**Sign, stated in advance**: **negative** — a broadly stronger US dollar during a US presidential election year
implies a WEAKER EUR/USD (fewer USD per EUR), the mirror-opposite sign convention from USD/JPY-X's own positive
prediction, following this track's own established, mechanical quoting-convention-flip rule (EUR/USD is quoted
USD-per-EUR; USD strength moves EUR/USD down).

## 3. Construction — frozen, identical to USD/JPY-X except for the sign

For every trading day `t` in the development block, compute `daily_ret[t] = ln(close[t]) − ln(close[t-1])`.
**Group A = election years**: 2008, 2012, 2016, 2020 within the development block; 2024 within the validation
block. **Group B = all other (non-election) years.**

**Statistical tool**: `block_bootstrap_difference` (`engine/features/significance.py`), `block_size=5`, matching
USD/JPY-X's own convention exactly — reused deliberately, not re-chosen (RESEARCH_RULES.md 0.11).

## 4. Sample period and split — identical to USD/JPY-X, not re-chosen

Development block: 2008-01-01 to 2021-12-31 (4 election years). Validation block: 2022-01-01 to 2024-12-31 (1
election year, 2024 — disclosed small-sample caveat, identical to USD/JPY-X's own). Holdout: 2025-01-01 to
present, reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference(election_year_returns, non_election_year_returns,
block_size_a=5, block_size_b=5)`, α=0.05, one-tailed **negative** (election-year mean < non-election-year
mean). Gate 2 (validation block): identical construction, run and reported regardless of Gate 1's outcome for
transparency, decisive only if Gate 1 first passes. **Disclosed in advance**: Gate 2's own election-year group
is a single calendar year (2024) — a genuinely small basis, matching USD/JPY-X's own disclosure standard.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2), with the same small-Gate-2-sample caveat applied.

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_W_election_year_seasonality"`, phase 5, trial 23 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No causal
mechanism or named loser is asserted (§2), consistent with RESEARCH_RULES.md 0.15's non-auto-rejection of calendar-
pattern claims. RESEARCH_RULES.md 0.7's staleness gate applies with particular force to any calendar/seasonal finding.
