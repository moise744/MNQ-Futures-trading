# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis O Pre-Registration: WTI Oil Price vs. Forward EUR/USD Returns

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 15 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — closing a genuine gap: the only pair never tested for oil

USD/JPY Hypothesis D (net-oil-importer/terms-of-trade channel, NOT SUPPORTED — dev wrong-signed near-miss,
validation strongly significant and correctly signed, later flagged as part of the 2022-2024-macro-anomalous-
window pattern) and GBP/USD Hypothesis C (North Sea petro-currency/net-exporter channel, NOT SUPPORTED, the
most internally inconsistent result in the track, a cross-block sign reversal at longer horizons) both tested
oil as a predictor. **EUR/USD has never been tested for oil** — a genuine, previously-unnoticed gap in this
track's own coverage, only surfaced by directly auditing every pair's own tested-hypothesis list this round.
This hypothesis closes that gap.

**Mechanism**: the eurozone, like Japan (USD/JPY-D's own mechanism), is a substantial net oil importer — rising
oil prices worsen the eurozone's own terms of trade and trade balance, a plausible drag on the euro. This
predicts EUR/USD's own forward return moves inversely with oil price changes (oil up → EUR weakens → fewer
dollars per euro → EUR/USD down), the mirror-image sign convention from USD/JPY-D's own predicted-positive
result, since EUR/USD quotes USD-per-EUR (the opposite convention from USD/JPY's own JPY-per-USD).

**Named participant**: not a single identifiable counterparty — a diffuse trade-balance/terms-of-trade
mechanism, matching USD/JPY-D's own already-disclosed departure from the strict name-the-loser standard for
this specific mechanism type.

**Sign, stated in advance**: **negative** — WTI oil's own daily price change is negatively correlated with
EUR/USD's own forward 1-day return.

## 2. Construction — frozen, identical to USD/JPY-D except the FX pair and sign

**Predictor**: WTI oil daily price change (`data/external_macro/fred_dcoilwtico.csv`, already owned, no new
data). **Response**: EUR/USD's own forward log return at three horizons (1d primary, 5d/10d secondary,
reported for transparency but not decisive per this track's own established discipline against acting on
unregistered secondary-horizon results). **Statistical tool**: `block_bootstrap_correlation`, `block_size`
matched to each horizon (identical to USD/JPY-D's own construction).

## 3. Sample period and split

Identical to USD/JPY-D: development block 2008-01-01 to 2021-12-31, validation block 2022-01-01 to 2024-12-31,
holdout 2025-present reserved.

## 4. Statistical test and decision rule

Gate 1 (dev block, 1d primary horizon): α=0.05, one-tailed negative (r < 0). Gate 2 (validation block): same
construction, run and reported regardless of Gate 1's outcome, decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (RESEARCH_RULES.md 0.2 — not a strategy).

## 5. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_O_oil_terms_of_trade"`, phase 5, trial 15 of the declared 40. Logged via
`engine/fxgold_eurusd_variant_budget.py`.

## 6. What this pre-registration explicitly does not claim

Raw edge only (0.2). No claim about USD/JPY-D's or GBP/USD-C's own (already NOT SUPPORTED, and disclosed as
mutually inconsistent with each other — one importer-framed, one exporter-framed) results — each pair's own
mechanism and sign are independently justified and tested on their own terms per RESEARCH_RULES.md 0.12. Unregistered
5d/10d horizons are disclosed if notable but never acted on within this same round (0.7), matching this
track's own established discipline for every prior multi-horizon test.
