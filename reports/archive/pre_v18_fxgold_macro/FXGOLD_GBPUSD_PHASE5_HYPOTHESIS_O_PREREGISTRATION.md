# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis O Pre-Registration: 2-Year Treasury Yield vs. Forward GBP/USD Returns

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 15 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — closing a genuine gap: GBP/USD is the only pair never tested for the 2-year yield (near-term Fed-expectations) channel

USD/JPY Hypothesis B and EUR/USD Hypothesis B both tested the 2-year Treasury yield (near-term Fed-policy-
expectations channel, distinct from the already-tested 10-year/blended-duration channel, Hypothesis A on all
three pairs) — both NOT SUPPORTED, clean nulls. **GBP/USD has never been tested for this specific channel** — a
genuine, previously-unnoticed gap only surfaced by directly auditing every pair's own tested-hypothesis list
this round (the same technique that surfaced the EUR/USD oil gap last round). GBP/USD's own "B" slot was
instead used for VIX (a different mechanism, tested earlier in that pair's own sequence) — the two pairs' own
hypothesis letters were assigned in the order each mechanism was actually tested per pair, not a strict 1:1
mechanism-to-letter mapping, which is exactly how this gap went unnoticed until a direct audit. This hypothesis
closes it.

**Mechanism**: identical to USD/JPY-B and EUR/USD-B's own — the 2-year Treasury yield reflects near-term Fed
policy-rate expectations more directly than the 10-year's own blended term-premium content; changes in
near-term rate expectations are predicted to move USD-denominated exchange rates via the interest-rate-
differential/carry channel.

**Sign, stated in advance**: **negative** — the 2-year Treasury yield's own daily change is negatively
correlated with GBP/USD's own forward 1-day return, mirroring EUR/USD-B's own sign convention (GBP/USD, like
EUR/USD, is quoted USD-per-GBP, the inverse convention from USD/JPY's own JPY-per-USD).

## 2. Construction — frozen, identical to USD/JPY-B and EUR/USD-B except the FX pair

**Predictor**: 2-year Treasury yield (DGS2) daily change (`data/external_macro/fred_dgs2.csv`, already owned,
no new data). **Response**: GBP/USD's own forward log return at three horizons (1d primary, 5d/10d secondary,
reported for transparency, never acted on within this same round per this track's own established discipline).
**Statistical tool**: `block_bootstrap_correlation`, `block_size` matched to each horizon.

## 3. Sample period and split

Identical to USD/JPY-B and EUR/USD-B: development block 2008-01-01 to 2021-12-31, validation block 2022-01-01
to 2024-12-31, holdout 2025-present reserved.

## 4. Statistical test and decision rule

Gate 1 (dev block, 1d primary horizon): α=0.05, one-tailed negative (r < 0). Gate 2 (validation block): same
construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_O_dgs2_yield_change"`, phase 5, trial 15 of the declared 40. Logged via
`engine/fxgold_gbpusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim that GBP/USD's own result will match USD/JPY-B's or EUR/USD-B's own (both already
NOT SUPPORTED, clean nulls) — each pair's own result stands on its own evidence per RESEARCH_RULES.md 0.12.
