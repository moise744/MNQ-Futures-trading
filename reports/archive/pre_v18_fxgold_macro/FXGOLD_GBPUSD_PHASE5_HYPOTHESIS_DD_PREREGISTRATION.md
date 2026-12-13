# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis DD Pre-Registration: Weekly Initial Jobless Claims (ICSA) — "Bad News Is Good News" Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 30 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). The third and final leg of the replication with USD/JPY Hypothesis
EE and EUR/USD Hypothesis CC (RESEARCH_RULES.md 0.11 reuse), sign matching EUR/USD-CC's own USD-per-foreign-currency
quoting convention.

## 1. Candidate and mechanism family

Completes the 3-pair replication of the ICSA "bad news is good news" discount-rate channel. Same mechanism and
named participant as GBP/USD's own already-closed rate-differential family (Hypotheses A, B, AA).

**Predicted sign for GBP/USD (USD-per-GBP convention): positive**, matching EUR/USD-CC's own convention.

## 2. Construction — frozen, identical to the prior two legs except the target instrument

`icsa_change[t] = ICSA[t] − ICSA[t-1]` (reused verbatim). For each ICSA report date `t`: GBP/USD daily close on
or immediately before the predictor-available date (`close_entry`), and the close 5 trading days later
(`close_exit`). `fwd_ret = ln(close_exit) − ln(close_entry)`.

**Statistical tool**: Pearson correlation between `icsa_change[t]` and `fwd_ret[t]` — identical to the prior
two legs.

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

`hypothesis_id="FXGOLD_GBPUSD_DD_icsa_jobless_claims"`, phase 5, trial 30 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Neither
USD/JPY-EE's nor EUR/USD-CC's own result is assumed to transfer here (RESEARCH_RULES.md 0.12) — independent evidence
tested fresh.
