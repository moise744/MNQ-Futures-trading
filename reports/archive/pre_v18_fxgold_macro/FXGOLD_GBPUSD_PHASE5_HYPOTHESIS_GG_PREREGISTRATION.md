# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis GG Pre-Registration: Advanced-Foreign-Economies Dollar Index Momentum — a G10-Targeted Refinement of the DTWEXBGS Momentum Family

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 33 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A genuinely new predictor for this track — not a cross-pair
replication of an already-closed result, but a structurally refined version of the already-closed DTWEXBGS-
momentum family (Hypotheses F/BB/CC), substituting a more precisely G10-matched dollar sub-index. **Tested on
GBP/USD first** — this pair has not yet gone first for a new predictor this session (every prior new predictor
was introduced on USD/JPY or EUR/USD), a deliberate choice to spread discovery-style testing across all three
pairs given USD/JPY's own now-critical budget scarcity.

## 1. Candidate and mechanism family

New data source acquired this round: `data/external_macro/fred_dtwexafegs.csv` (Nominal Advanced Foreign
Economies U.S. Dollar Index, FRED series `DTWEXAFEGS`, daily, 2006-present, downloaded via
`scripts/download_fred_dtwexafegs.py`, the same reliable single-request public FRED CSV endpoint already used
throughout this session). **This is genuinely distinct from the broad dollar index (DTWEXBGS) already used in
Hypotheses F/AA/BB/CC/FF**: DTWEXBGS is a ~26-currency broad basket including many emerging-market currencies;
DTWEXAFEGS is the "advanced foreign economies" sub-basket specifically, composed of major-economy currencies
(EUR, GBP, JPY, CAD, and similar) — **GBP is literally one of this sub-index's own constituents**, unlike the
broad index, which mixes in EM-specific risk-premium dynamics that may dilute or contaminate its relationship
with a specific major pair like GBP/USD.

**Mechanism**: Hypothesis F (USD/JPY) found the broad dollar index's own already-realized prior-day momentum a
genuine near-miss forecasting USD/JPY's own forward return (p=0.0628); Hypotheses BB (EUR/USD) and CC (GBP/USD,
this pair's own prior attempt) found essentially no such relationship using the broad index. This hypothesis
tests whether a **more precisely targeted** dollar-momentum measure — one that excludes EM-currency noise
entirely — shows a cleaner or stronger relationship for GBP/USD specifically than the broad index did.
**Predicted sign: negative** (GBP/USD's own USD-per-GBP convention — advanced-economies dollar strength
persisting implies GBP/USD falling further).

**Named participant**: unchanged momentum/flow-persistence mechanism already invoked by the DTWEXBGS-momentum
family — short-lived directional persistence in broad risk-currency positioning, now measured on a sub-basket
that excludes EM-specific dynamics.

## 2. Construction — frozen, mirrors Hypothesis CC's own exactly except the predictor series

`dtwexafegs_mom[t] = ln(DTWEXAFEGS[t]) − ln(DTWEXAFEGS[t-1])` — the advanced-economies dollar index's own
already-realized prior-day return, fully known at decision time (identical construction logic to Hypothesis
F's own `dxy_mom`, substituting DTWEXAFEGS for DTWEXBGS). `gbpusd_fwd_ret[t] = ln(close[t+1]) − ln(close[t])`.

**Statistical tool**: Pearson correlation between `dtwexafegs_mom[t]` and `gbpusd_fwd_ret[t]` — a univariate
raw-edge test (not the OLS decomposition used by the earlier BB/CC family), since this hypothesis is testing
the predictor itself, not decomposing it against VIX.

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

`hypothesis_id="FXGOLD_GBPUSD_GG_dtwexafegs_momentum"`, phase 5, trial 33 of the declared 40. Whether to
replicate on EUR/USD and/or USD/JPY will be decided after this result, weighing its own strength against each
pair's remaining budget — USD/JPY's own critical scarcity (4 remaining) means a USD/JPY replication will only
be pursued if this result is genuinely compelling.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Does not
reopen or change Hypothesis CC's own already-closed disposition (RESEARCH_RULES.md 0.7/0.22) — a genuinely new
predictor construction, not a re-specification of CC's own already-seen result. No result from any other
predictor in this track is assumed to transfer here (RESEARCH_RULES.md 0.12).
