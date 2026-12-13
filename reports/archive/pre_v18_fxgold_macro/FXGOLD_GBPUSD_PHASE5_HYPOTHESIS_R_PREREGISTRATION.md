# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis R Pre-Registration: Broad Dollar Index (DTWEXBGS) Momentum/Persistence

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 18 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — the third and final leg of the DTWEXBGS momentum/persistence replication

USD/JPY Hypothesis F tested whether the broad dollar index's (DTWEXBGS) own recent directional move predicts
its continuation into the next trading day and found a genuine near-miss (correctly signed, p=0.0628,
notably the first USD/JPY hypothesis in this track NOT to show the recurring dev-fail/validation-pass
pattern). EUR/USD Hypothesis R tested the same channel and found a clean, decisive null on both gates
(p=0.7292 dev, p=0.7512 validation), materially *weaker* than USD/JPY-F's own near-miss despite EUR's own
disclosed, materially larger DTWEXBGS component weight — a genuinely informative contrast, since a larger
component overlap should, if circularity were the driver, produce a *stronger* apparent correlation, not a
weaker one. **GBP/USD has never been tested for this channel.** This hypothesis completes the replication
across all three pairs, the natural next step named explicitly in EUR/USD-R's own results.

**Mechanism**: identical to USD/JPY-F and EUR/USD-R's own — broad-based dollar strength (a composite measure
less noisy than any single bilateral pair) may reflect a persistent capital-flow trend that continues to
express itself over the following trading day, rather than fully reversing or stalling instantly. Reasoned
fresh for GBP/USD's own quoting convention (RESEARCH_RULES.md 0.12) — no result is assumed to transfer from either
prior leg.

**Named participant**: identical to both prior legs' own — momentum/trend-following capital that reacts to and
reinforces an already-established directional move.

**Data source**: FRED series `DTWEXBGS`, already downloaded and verified — `data/external_macro/
fred_dtwexbgs.csv`, the identical file already used for USD/JPY-F and EUR/USD-R. Reused per RESEARCH_RULES.md 0.11 as a
data source only — no result transfer per 0.12.

**A disclosed construction caveat, stated explicitly in advance, positioned between the two already-tested
pairs' own disclosed overlap magnitude**: DTWEXBGS is a trade-weighted basket of major foreign currencies
against the dollar, and the British pound is one of its component currencies — a smaller weight than the euro
(the largest single component, per EUR/USD-R's own disclosure) but a larger weight than the Japanese yen
carries (per USD/JPY-F's own disclosure) in the same broad index, reflecting the relative trade-weight
ordering of these three currencies in the US's own trading-partner composition. This creates a definitional
overlap between the predictor and the target intermediate in magnitude between the two already-tested pairs'
own disclosed cases. The 1-day lag still tests genuine day-over-day persistence, not a same-day mechanical
relationship, but this intermediate overlap should be weighed accordingly when interpreting any result here.

**Sign, stated in advance**: **negative** — matching EUR/USD Hypothesis R's own sign (no additional flip
between pairs sharing the same quoting convention). GBP/USD, like EUR/USD, is quoted USD-per-GBP, the inverse
convention from USD/JPY's own JPY-per-USD.

## 2. Construction — frozen, identical to USD/JPY-F and EUR/USD-R except the FX pair

`dxy_change[t] = DTWEXBGS[t] − DTWEXBGS[t-1]`. `fwd_return[t+1] = ln(GBPUSD_close[t+1]) − ln(GBPUSD_close[t])`,
identical target construction to every prior GBP/USD hypothesis in this track. Same one-day lag, same
no-lookahead reasoning. **Statistical tool**: `block_bootstrap_correlation`, three horizons (1d primary, 5d/10d
secondary, reported for transparency, never acted on within this same round).

## 3. Sample period and split — identical to both prior legs and every prior GBP/USD hypothesis (0.19 consistency)

Development block: 2008-01-01 to 2021-12-31. Validation block: 2022-01-01 to 2024-12-31. Holdout: 2025-present,
reserved, untouched.

## 4. Statistical test and decision rule

Gate 1 (dev block, primary 1d horizon): `block_bootstrap_correlation`, α=0.05, one-tailed negative (r < 0).
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy; and, per §1's disclosed
  component-overlap caveat, any SUPPORTED disposition here would warrant the same GBP-excluded-dollar-index
  follow-up check already named for the other two pairs' own pre-registrations, before being treated as fully
  clean evidence).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_R_dtwexbgs_momentum"`, phase 5, trial 18 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that GBP/USD's own result will match either USD/JPY-F's near-miss or EUR/USD-R's
own clean null — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12. Given GBP/USD's own
intermediate disclosed component-overlap magnitude relative to the other two pairs, no assumption is made
about whether its own result will fall between the two already-tested pairs' own outcomes or diverge entirely
— this is exactly the open question this hypothesis is designed to answer.
