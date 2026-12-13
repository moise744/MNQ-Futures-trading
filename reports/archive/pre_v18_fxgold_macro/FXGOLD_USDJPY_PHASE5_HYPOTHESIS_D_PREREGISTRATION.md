# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis D Pre-Registration: Oil Price Changes as a Leading Indicator for USD/JPY via Japan's Terms-of-Trade Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 4 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate — a genuinely distinct mechanism from A/B/C

Hypotheses A/B (rate differentials) and C (risk sentiment/safe-haven) are all now closed, NOT SUPPORTED. This
hypothesis tests a third, independent mechanism family: **Japan's own terms-of-trade sensitivity to oil
prices**. Japan is a large net oil importer with minimal domestic energy production — a sustained rise in oil
prices directly worsens Japan's trade balance (a larger import bill, all else equal), which should weaken the
yen on a fundamentals basis, independent of both interest-rate differentials and broad risk sentiment. This is
a distinct causal chain from Hypothesis C's own carry-trade/risk-sentiment story, even though oil-price spikes
and risk-off episodes sometimes co-occur — this hypothesis's mechanism operates through Japan's own trade
balance specifically, not global risk appetite. Connects to this track's own Kathy Lien seed corpus's repeated
oil-as-a-structural-currency-driver theme (seed #26, oil→CAD; the "if oil is low, nobody gives a ---- about
Iran" framing and multiple oil-driven-FX-flow discussions throughout the Phase 1 report).

## 2. Mechanism, named participant, and sign

**Mechanism**: rising oil prices increase Japan's energy import bill, worsening its trade balance and reducing
net demand for yen from Japanese exporters/importers repatriating trade flows, predicting USD/JPY
**appreciation** (yen weakness) following an oil price increase.

**Named participant**: Japanese energy importers and the broader current-account flow they represent — as oil
prices rise, more yen must be sold (converted to USD or other currencies) to pay for the same volume of
imported energy, a structural, non-speculative selling pressure on the yen distinct from any leveraged
carry-trade position.

**Sign, stated in advance**: **positive** — a rise in WTI crude oil predicts USD/JPY appreciation over the
following period.

## 3. Construction — frozen

`oil_change[t] = DCOILWTICO[t] - DCOILWTICO[t-1]` (FRED series DCOILWTICO, already downloaded,
`data/external_macro/fred_dcoilwtico.csv`, originally fetched for XAU/USD Hypothesis H24 — reused per RESEARCH_RULES.md
0.11). `fwd_return[t+1] = ln(USDJPY_close[t+1]) - ln(USDJPY_close[t])`, identical target construction to
Hypotheses A/B/C. Same one-day lag, same no-lookahead reasoning.

## 4. Sample period and split — identical to Hypotheses A/B/C (0.19 consistency)

Dev 2008-01-01→2021-12-31 (includes the 2008 oil-price collapse, the 2014-2016 oil crash, and 2020's brief
negative-price episode — genuinely useful regime coverage), validation 2022-01-01→2024-12-31 (includes the
2022 oil-price spike following Russia's invasion of Ukraine), holdout 2025-01-01→present (reserved, untouched).

## 5. Statistical test and decision rule — identical structure to A/B/C

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **positive**.
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only
if Gate 1 first passes.

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_D_oil_terms_of_trade"`, phase 5, trial 4 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing.
