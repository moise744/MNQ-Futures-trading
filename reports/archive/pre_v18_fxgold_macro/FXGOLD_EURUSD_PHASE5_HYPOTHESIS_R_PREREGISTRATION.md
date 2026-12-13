# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis R Pre-Registration: Broad Dollar Index (DTWEXBGS) Momentum/Persistence

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 18 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — closing the second known coverage gap: EUR/USD and GBP/USD were never tested for the DTWEXBGS momentum/persistence channel

USD/JPY Hypothesis F tested whether the broad dollar index's (DTWEXBGS) own recent directional move predicts
its continuation into the next trading day — a self-referential dollar-momentum/persistence mechanism,
genuinely distinct from every rate/risk/oil/calendar-driven predictor already tested in this track. **A near-
miss result** (correctly signed, p=0.0628, RESEARCH_RULES.md v17.152), notably the *first* USD/JPY hypothesis in this
track NOT to show the recurring dev-fail/validation-pass pattern (DTWEXBGS's own validation-block result was
essentially null and wrong-signed, r=−0.0066, p=0.8608 — no inflation in the already-confirmed anomalous
2022-2024 window, unlike the yield/oil/calendar predictors). **EUR/USD and GBP/USD have never been tested for
this same channel** — a genuine coverage gap surfaced by directly auditing every pair's own tested-hypothesis
list. This hypothesis closes it for EUR/USD; a matching GBP/USD hypothesis is named as the natural next step.

**Mechanism**: identical to USD/JPY-F's own — broad-based dollar strength (a composite measure less noisy than
any single bilateral pair) may reflect a persistent capital-flow trend that continues to express itself over
the following trading day, rather than fully reversing or stalling instantly. Reasoned fresh for EUR/USD's own
quoting convention (RESEARCH_RULES.md 0.12) — no result is assumed to transfer from USD/JPY-F.

**Named participant**: identical to USD/JPY-F's own — momentum/trend-following capital that reacts to and
reinforces an already-established directional move.

**Data source**: FRED series `DTWEXBGS`, already downloaded and verified — `data/external_macro/
fred_dtwexbgs.csv`, the identical file already used for USD/JPY-F (and, before that, MNQ Hypothesis JJJ).
Reused per RESEARCH_RULES.md 0.11 as a data source only — no result transfer per 0.12.

**A disclosed construction caveat, materially stronger for EUR/USD than it was for USD/JPY-F, stated
explicitly in advance**: DTWEXBGS is a trade-weighted basket of major foreign currencies against the dollar,
and the euro is one of its largest single component currencies (a substantially larger weight than the
Japanese yen carries in the same index) — this creates a materially larger definitional overlap between the
predictor (a broad dollar index EUR itself heavily influences) and the target (EUR/USD's own return) than
existed for USD/JPY-F. The 1-day lag (yesterday's DTWEXBGS change predicting tomorrow's EUR/USD return) still
tests genuine day-over-day persistence, not a same-day mechanical relationship, but this stronger component
overlap must be weighed more heavily than it was for USD/JPY-F when interpreting any result here — disclosed
here explicitly, not discovered only in the results write-up, exactly matching USD/JPY-F's own disclosure
standard but strengthened to reflect EUR's own larger index weight.

**Sign, stated in advance**: **negative** — broad dollar strength on day `t` predicts EUR/USD *depreciation*
(fewer dollars needed to buy one euro as the dollar strengthens) on day `t+1`. This is the mirror-opposite sign
from USD/JPY-F's own positive convention, following the identical quoting-convention flip already established
throughout this track for every other USD-strength-related predictor (e.g., Hypotheses A/B's own yield-channel
sign flips).

## 2. Construction — frozen, identical to USD/JPY-F except the FX pair and sign

`dxy_change[t] = DTWEXBGS[t] − DTWEXBGS[t-1]`. `fwd_return[t+1] = ln(EURUSD_close[t+1]) − ln(EURUSD_close[t])`,
identical target construction to every prior EUR/USD hypothesis in this track. Same one-day lag, same
no-lookahead reasoning. **Statistical tool**: `block_bootstrap_correlation`, three horizons (1d primary, 5d/10d
secondary, reported for transparency, never acted on within this same round).

## 3. Sample period and split — identical to USD/JPY-F and every prior EUR/USD hypothesis (0.19 consistency)

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-present,
reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block, primary 1d horizon): `block_bootstrap_correlation`, α=0.05, one-tailed negative (r < 0).
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy; and given DTWEXBGS's own
  materially larger EUR-component overlap disclosed in §1, any SUPPORTED disposition here would warrant a
  follow-up check using a EUR-excluded dollar index, if one is easily available, before being treated as fully
  clean evidence — a stronger version of the same caveat USD/JPY-F's own pre-registration already carried).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_R_dtwexbgs_momentum"`, phase 5, trial 18 of the declared 40. Logged via
`engine/fxgold_eurusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that EUR/USD's own result will match USD/JPY-F's own near-miss — each pair's own
result stands on its own evidence per RESEARCH_RULES.md 0.12. Given the materially stronger disclosed component-overlap
caveat for EUR/USD specifically, any result here (SUPPORTED or NOT SUPPORTED) must be read with that caveat
explicitly in mind, more so than for USD/JPY-F.
