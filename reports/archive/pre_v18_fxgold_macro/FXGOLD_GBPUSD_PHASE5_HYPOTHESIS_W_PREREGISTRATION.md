# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis W Pre-Registration: US Presidential Election-Year Seasonality

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 23 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the third and final leg of the election-year-seasonality replication

USD/JPY Hypothesis X and EUR/USD Hypothesis W both tested US-presidential-election-year seasonality
(year-identity, a third calendar dimension distinct from month-identity and day-of-month-position) and both
found clean, uninformative nulls: USD/JPY-X wrong-signed on development (p=0.3908), EUR/USD-W also wrong-
signed on development but even flatter (p=0.5844); both correctly-signed-but-far-from-significant on the
small validation block. This hypothesis completes the 3-pair replication on GBP/USD — a genuinely new pair-
level test, not a re-specification of either already-closed result (RESEARCH_RULES.md 0.19), using the same fixed
historical fact and zero new data.

Sourced from the same Kathy Lien Research Foundation seed #88 (`FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`
§2j): "the dollar rallied in 9 of 11 [presidential] election years." Per RESEARCH_RULES.md 0.12/0.15, rank-6 only,
tested fresh on this project's own independently-verified GBP/USD data.

## 2. Mechanism, named participant, and sign

**Mechanism**: identical disclosure standard as USD/JPY-X and EUR/USD-W — no single decisive causal story is
offered. The same candidate explanations (reduced pre-election policy-uncertainty resolution, fiscal/campaign-
spending demand effects, or a purely statistical small-sample artifact) remain unresolved and unranked.

**Named participant**: none — an explicit, disclosed departure from RESEARCH_RULES.md 0.6's usual standard, matching
Hypotheses E, M, X, and W's own disclosure.

**Sign, stated in advance**: **negative** — a broadly stronger US dollar during a US presidential election year
implies a WEAKER GBP/USD (fewer USD per GBP), matching EUR/USD-W's own quoting-convention-flip logic (GBP/USD
is quoted USD-per-GBP, sharing EUR/USD's own convention, both the mirror of USD/JPY's own JPY-per-USD
convention).

## 3. Construction — frozen, identical to USD/JPY-X and EUR/USD-W except for the underlying pair

For every trading day `t` in the development block, compute `daily_ret[t] = ln(close[t]) − ln(close[t-1])`.
**Group A = election years**: 2008, 2012, 2016, 2020 within the development block; 2024 within the validation
block. **Group B = all other (non-election) years.**

**Statistical tool**: `block_bootstrap_difference` (`engine/features/significance.py`), `block_size=5`, matching
both prior legs' own convention exactly — reused deliberately, not re-chosen (RESEARCH_RULES.md 0.11).

## 4. Sample period and split — identical to the prior two legs, not re-chosen

Development block: 2008-01-01 to 2021-12-31 (4 election years). Validation block: 2022-01-01 to 2024-12-31 (1
election year, 2024 — disclosed small-sample caveat, identical to the prior two legs' own). Holdout:
2025-01-01 to present, reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference(election_year_returns, non_election_year_returns,
block_size_a=5, block_size_b=5)`, α=0.05, one-tailed **negative** (election-year mean < non-election-year
mean). Gate 2 (validation block): identical construction, run and reported regardless of Gate 1's outcome for
transparency, decisive only if Gate 1 first passes. **Disclosed in advance**: Gate 2's own election-year group
is a single calendar year (2024) — a genuinely small basis, matching the prior two legs' own disclosure
standard.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2), with the same small-Gate-2-sample caveat applied.

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_W_election_year_seasonality"`, phase 5, trial 23 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No causal
mechanism or named loser is asserted (§2), consistent with RESEARCH_RULES.md 0.15's non-auto-rejection of calendar-
pattern claims. RESEARCH_RULES.md 0.7's staleness gate applies with particular force to any calendar/seasonal finding.
