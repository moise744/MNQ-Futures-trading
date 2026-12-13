# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis DD Pre-Registration: University of Michigan Consumer Sentiment — Growth-Expectations/Discount-Rate Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 30 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20). A direct cross-pair replication of USD/JPY Hypothesis HH's own
construction (RESEARCH_RULES.md 0.11 reuse of the already-owned UMCSENT data source and construction), sign flipped
for EUR/USD's own USD-per-EUR quoting convention.

## 1. Candidate and mechanism family

USD/JPY-HH tested University of Michigan Consumer Sentiment (UMCSENT) month-over-month change as a growth-
expectations/discount-rate signal on USD/JPY, closing NOT SUPPORTED with a within-hypothesis sign flip (dev
wrong-signed, validation correctly-signed-but-weak). This hypothesis tests the same construction on EUR/USD,
genuinely fresh evidence per RESEARCH_RULES.md 0.12's non-transfer principle — USD/JPY-HH's own result is not assumed
to carry over.

**Mechanism**: unchanged from USD/JPY-HH — rising US consumer sentiment signals stronger expected US
consumption growth, implying less urgency for the Fed to cut rates, supporting relatively higher US real rates
and a stronger dollar. **Predicted sign for EUR/USD (USD-per-EUR convention): negative** — rising US consumer
sentiment (dollar strengthening) correlates with EUR/USD *falling* — the mirror-opposite of USD/JPY-HH's own
predicted positive sign.

**Named participant**: unchanged from EUR/USD's own already-closed rate-differential family (Hypotheses A, B,
AA) — rate-sensitive global capital repricing US Fed-policy expectations, here triggered by a forward-looking
survey rather than a hard data release.

## 2. Construction — frozen, identical to USD/JPY-HH except sign and target instrument

`umcsent_change[m] = UMCSENT[m] − UMCSENT[m−1]` (reused verbatim, `data/external_macro/fred_umcsent.csv`).
Monthly EUR/USD closes resampled from the canonical M1 corpus (`resample(minute, "MS")`). `fwd_ret[m] =
ln(close[m+1]) − ln(close[m])` — the return realized during month `m+1`, following month `m`'s own
already-known sentiment change, avoiding lookahead.

**Statistical tool**: Pearson correlation between `umcsent_change[m]` and `fwd_ret[m]` — identical to
USD/JPY-HH.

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

`hypothesis_id="FXGOLD_EURUSD_DD_umcsent_consumer_sentiment"`, phase 5, trial 30 of the declared 40.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. USD/JPY-HH's
own result is not assumed to transfer here (RESEARCH_RULES.md 0.12) — independent evidence tested fresh.
