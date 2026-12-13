# XAU/USD Phase 5 — Hypothesis H58 Pre-Registration: Bitcoin's Own Return and Gold's Own Forward Return — "Digital Gold" Substitution vs. Complementary Co-Movement

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** A genuinely new asset class
and mechanism family for this track — cryptocurrency markets — deliberately distinct from every cross-asset
test already run (silver H7/H32, USD H8, JPY H19/H20, oil H24/H25, EUR/USD H40, equity VIX H53).

## 1. Novelty check (RESEARCH_RULES.md 0.22)

Searched all of H1-H57's own results files for "Bitcoin," "BTC," or "crypto" — no match. No prior XAU/USD
hypothesis has used cryptocurrency-market data. This is a genuinely distinct asset class from every other
predictor already tested — not a derivative-market pricing signal (GVZ, VIX), not a futures-positioning
signal (COT), not a search-attention signal (Trends), not a traditional cross-commodity/cross-currency
relationship (silver, USD, JPY, oil, EUR/USD) — but a modern, actively-discussed alternative store-of-value
asset with no traditional-market analogue on this track.

## 2. Mechanism (RESEARCH_RULES.md 0.6) — deliberately two-sided, sign not presupposed

Bitcoin has been informally positioned by market commentators (a real, actively-discussed narrative, not
invented for this test) as "digital gold" — a modern, competing alternative store-of-value asset. This
narrative admits two directly competing, equally plausible mechanisms, and — matching this track's own
established practice for genuinely open questions (H2, H56) — this hypothesis does not presuppose which one
(if either) dominates:

- **(a) Substitution/competition mechanism**: capital flowing into Bitcoin draws investment demand AWAY from
  gold (both competing for the same "alternative hard asset" allocation) — predicting a NEGATIVE relationship
  (strong BTC returns → weaker gold returns).
- **(b) Complementary macro-co-movement mechanism**: both are alternative assets whose demand is driven by
  similar macro forces (loose monetary policy, inflation concerns, broad "flight from fiat currency"), moving
  together rather than competing — predicting a POSITIVE relationship (strong BTC returns → stronger gold
  returns, both reflecting the same underlying macro driver).

**Named loser, stated for whichever sign the data supports**: under (a), an investor who holds both assets
assuming they diversify each other, when in fact they compete for and cannibalize the same allocation demand.
Under (b), a trader treating gold and Bitcoin as unrelated, uncorrelated assets, missing a genuine shared
macro-driver signal that could inform either position.

## 3. Construction — forward-lagged, avoiding the H19-style contemporaneous trap

- **Predictor**: Bitcoin's (BTC-USD) own daily return on day *t*, sourced from Yahoo Finance's public chart
  API (`https://query1.finance.yahoo.com/v8/finance/chart/BTC-USD`, no API key — confirmed accessible,
  coverage from 2014-09-17), the same public, no-auth data-access pattern already used elsewhere in this
  project's own history for DXY.
- **Target**: gold's own return on the FOLLOWING trading day, *t+1* (daily close-to-close), from the canonical
  Dukascopy M1 corpus resampled to daily via `engine.xauusd_corpus.resample`. **Deliberately forward-lagged as
  the PRIMARY test, not contemporaneous** — this project's own H19 finding (a strong contemporaneous
  correlation that vanished once properly lagged) is the direct, disclosed reason this design tests the
  lagged relationship from the start, not as an afterthought.
- **Test**: `block_bootstrap_correlation`, two-sided (no sign predicted in advance).
- **Disclosed data-availability note**: BTC-USD data begins 2014-09-17 — the dev-block gate therefore runs on
  2014-09-17 → 2018-12-31 (a restriction matching the same kind already used for H50's GVZ and H56/H57's
  Google Trends coverage).

## 4. Decision rule (frozen, two-gate, two-sided)

- **Gate 1 (dev, 2014-09-17 → 2018-12-31)**: |r| significance at p < 0.05 (two-sided — either sign counts).
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind)**: same sign as Gate 1's own observed sign,
  AND p < 0.05.
- Both gates required for SUPPORTED. Holdout (2023-01-01 → 2026-08-07) untouched.

## 5. Self-test plan

A synthetic panel with a known exact BTC-return(day t) → gold-return(day t+1) relationship, verifying the
one-day lag is applied correctly (BTC's return on day t predicts gold's return on day t+1, never the same
day's own contemporaneous gold return) before touching real data.
