# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis GG Pre-Registration: Advanced-Foreign-Economies Dollar Index Momentum — a G10-Targeted Refinement of the DTWEXBGS Momentum Family

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 33 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A direct cross-pair replication of GBP/USD Hypothesis GG's own
construction (RESEARCH_RULES.md 0.11 reuse of the already-owned DTWEXAFEGS data source and construction), sign flipped
for EUR/USD's own USD-per-EUR quoting convention.

## 1. Candidate and mechanism family

GBP/USD-GG tested whether DTWEXAFEGS's (the "advanced foreign economies" G10-targeted dollar sub-index,
excluding EM-currency noise) own already-realized momentum forecasts GBP/USD's own forward return, closing NOT
SUPPORTED but with a genuinely ambiguous shape: both gates were individually near-misses (dev p=0.0790,
validation p=0.0667), pointing in opposite directions, at a materially larger daily-cadence sample size than
this track's own monthly discount-rate-channel family. This hypothesis tests the identical construction on
EUR/USD — EUR is likewise a literal constituent of DTWEXAFEGS, unlike the broad DTWEXBGS index's own diluting
EM-currency components — genuinely fresh evidence per RESEARCH_RULES.md 0.12's non-transfer principle.

**Predicted sign for EUR/USD (USD-per-EUR convention): negative**, matching GBP/USD-GG's own convention.

**Named participant**: unchanged momentum/flow-persistence mechanism already invoked by the DTWEXBGS-momentum
family (Hypotheses F/BB/CC/GG).

## 2. Construction — frozen, identical to GBP/USD-GG except the target instrument

`dtwexafegs_mom[t] = ln(DTWEXAFEGS[t]) − ln(DTWEXAFEGS[t-1])` (reused verbatim). `eurusd_fwd_ret[t] =
ln(close[t+1]) − ln(close[t])`.

**Statistical tool**: Pearson correlation between `dtwexafegs_mom[t]` and `eurusd_fwd_ret[t]` — identical to
GBP/USD-GG.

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

`hypothesis_id="FXGOLD_EURUSD_GG_dtwexafegs_momentum"`, phase 5, trial 33 of the declared 40. Whether to
replicate on USD/JPY will be decided after this result, weighing its own strength against USD/JPY's own
critically scarce remaining budget (4 of 40).

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. GBP/USD-GG's
own result is not assumed to transfer here (RESEARCH_RULES.md 0.12) — independent evidence tested fresh.
