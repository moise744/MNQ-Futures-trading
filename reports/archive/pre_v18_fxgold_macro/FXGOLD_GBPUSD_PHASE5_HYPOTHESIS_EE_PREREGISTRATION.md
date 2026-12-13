# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis EE Pre-Registration: University of Michigan Consumer Sentiment — Growth-Expectations/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 31 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). The third and final leg of the replication with USD/JPY Hypothesis
HH and EUR/USD Hypothesis DD (RESEARCH_RULES.md 0.11 reuse), sign matching EUR/USD-DD's own USD-per-foreign-currency
quoting convention.

## 1. Candidate and mechanism family

Completes the 3-pair replication of the UMCSENT growth-expectations/discount-rate channel. Same mechanism and
named participant as GBP/USD's own already-closed rate-differential family (Hypotheses A, B, AA).

**Predicted sign for GBP/USD (USD-per-GBP convention): negative**, matching EUR/USD-DD's own convention.

## 2. Construction — frozen, identical to the prior two legs except the target instrument

`umcsent_change[m] = UMCSENT[m] − UMCSENT[m−1]` (reused verbatim). Monthly GBP/USD closes resampled from the
canonical M1 corpus. `fwd_ret[m] = ln(close[m+1]) − ln(close[m])`.

**Statistical tool**: Pearson correlation between `umcsent_change[m]` and `fwd_ret[m]` — identical to the
prior two legs.

## 3. Sample period and split — the track's own standard three-way split

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-01-01
to present, reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block): Pearson correlation, α=0.05, one-tailed negative. Gate 2 (validation block): identical
construction, run and reported regardless of Gate 1's outcome for transparency, decisive only if Gate 1 first
passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level only (0.2).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_EE_umcsent_consumer_sentiment"`, phase 5, trial 31 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Neither
USD/JPY-HH's nor EUR/USD-DD's own result is assumed to transfer here (RESEARCH_RULES.md 0.12) — independent evidence
tested fresh.
