# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis CC Pre-Registration: Weekly Initial Jobless Claims (ICSA) — "Bad News Is Good News" Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 29 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A direct cross-pair replication of USD/JPY Hypothesis EE's own
construction (RESEARCH_RULES.md 0.11 reuse of the already-owned ICSA data source and construction), sign flipped for
EUR/USD's own USD-per-EUR quoting convention.

## 1. Candidate and mechanism family

USD/JPY-EE tested weekly initial jobless claims (FRED ICSA) as a "bad news is good news" discount-rate signal
on USD/JPY, closing with a clean, uninformative null (correctly signed but weak in both blocks). This
hypothesis tests the same construction on EUR/USD, genuinely fresh evidence per RESEARCH_RULES.md 0.12's non-transfer
principle — USD/JPY-EE's own null result is not assumed to carry over.

**Mechanism**: rising initial claims signal US labor-market weakness, expected to shift Fed policy expectations
toward easier/lower future rates, reducing the US's own relative real-rate advantage and weakening the dollar
broadly. **Predicted sign for EUR/USD (USD-per-EUR convention): positive** — rising ICSA (claims increasing,
dollar weaker) correlates with EUR/USD *rising* — the mirror-opposite of USD/JPY-EE's own predicted negative
sign.

**Named participant**: unchanged from EUR/USD's own already-closed rate-differential family (Hypotheses A, B,
AA) — rate-sensitive global capital repricing US Fed-policy expectations, here triggered by a labor-market
surprise rather than a yield-level change directly.

## 2. Construction — frozen, identical to USD/JPY-EE except sign and target instrument

`icsa_change[t] = ICSA[t] − ICSA[t-1]` (reused verbatim, `data/external_macro/fred_icsa.csv`). For each ICSA
report date `t`: EUR/USD daily close on or immediately before the predictor-available date (`close_entry`),
and the close 5 trading days later (`close_exit`, this track's own established 1-week-forward convention for
weekly-cadence predictors). `fwd_ret = ln(close_exit) − ln(close_entry)`.

**Statistical tool**: Pearson correlation between `icsa_change[t]` and `fwd_ret[t]` — identical to USD/JPY-EE.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed positive. Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_CC_icsa_jobless_claims"`, phase 5, trial 29 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. USD/JPY-EE's
own null result is not assumed to transfer here (RESEARCH_RULES.md 0.12) — independent evidence tested fresh.
