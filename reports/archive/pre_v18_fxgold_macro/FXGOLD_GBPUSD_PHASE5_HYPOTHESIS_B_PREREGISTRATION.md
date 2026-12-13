# FX & XAU/USD Track — GBP/USD Phase 5 — Hypothesis B Pre-Registration: VIX (Risk-Sentiment) Changes as a Leading Indicator for GBP/USD via the Risk-Currency/Safe-Haven-Demand Channel

**Track:** FX & XAU/USD, pair: **GBP/USD**. **Phase:** 5, trial 2 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to prior hypotheses

GBP/USD Hypothesis A (10-year Treasury yield, NOT SUPPORTED — `reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_A_
RESULTS.md`) tested a rate-differential channel, now the fourth of five such yield-family tests across three
pairs to fail its own Gate 1. **This hypothesis tests the risk-sentiment/VIX channel already tested for USD/JPY
(Hypothesis C) and EUR/USD (Hypothesis C)** — a genuinely distinct mechanism family, not a variant (RESEARCH_RULES.md
0.19), continuing this track's own established cross-pair-replication design for this specific mechanism.

**Why GBP specifically is a reasonably clean test of this channel**: like EUR, sterling has no strong
independent safe-haven narrative of its own (unlike JPY, whose case is genuinely contested — USD/JPY-C found a
decisively wrong-signed result there). GBP/USD-B is therefore expected, under the conventional view, to behave
similarly to EUR/USD-C (a risk-off-driven dollar-demand/sterling-weakness prediction) rather than to USD/JPY-C's
own more contested case — but this is stated as an expectation to be tested, not assumed. **The same
disambiguation caveat already disclosed for EUR/USD-C applies identically here**: this design cannot separate
"sterling is a risk-sensitive currency sold in a flight to safety" from "the dollar is a dominant safe haven
regardless of counterparty" — both predict the same sign for this pair.

## 2. Mechanism, named participant, and sign

**Mechanism**: the VIX is a standard proxy for broad market risk sentiment/fear. Rising risk aversion is
associated with deleveraging out of higher-beta, growth-sensitive currencies (sterling among them, particularly
given the UK's own large financial-services sector and current-account deficit, both of which are argued in
parts of the Kathy Lien seed corpus to make GBP comparatively sensitive to global risk appetite) and into
perceived safe havens. This predicts GBP/USD **depreciation** (USD strengthening against GBP) following a VIX
increase.

**Named participant**: the same broad deleveraging/flight-to-quality participant already named in USD/JPY-C
and EUR/USD-C, here reducing GBP exposure specifically.

**Sign, stated in advance**: **negative** (VIX up → GBP/USD forward return down).

## 3. Construction — frozen, structurally identical to USD/JPY-C and EUR/USD-C except the pair

`vix_change[t] = VIXCLS[t] - VIXCLS[t-1]` (FRED series VIXCLS, already downloaded and verified, reused per
RESEARCH_RULES.md 0.11). `fwd_return[t+1] = ln(GBPUSD_close[t+1]) - ln(GBPUSD_close[t])`. Same one-day-lag, no-lookahead
reasoning as every prior hypothesis in this track.

## 4. Sample period and split — identical to GBP/USD-A, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31 (includes the 2008 GFC and 2020 COVID crash), validation 2022-01-01→2024-12-31,
holdout 2025-01-01→present (reserved, untouched). Per this track's own standing caution
(`reports/FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`), any Gate-2-only pass is read with
elevated default skepticism — Gate 1 remains this hypothesis's own decisive test.

## 5. Statistical test and decision rule — identical structure to prior hypotheses

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**.
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — and, per §1's caveat, does not itself disambiguate
  "GBP is risky" from "USD is a safe haven").

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_GBPUSD_B_vix_risk_sentiment"`, phase 5, trial 2 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Per §1, a
SUPPORTED result would not distinguish between the two competing causal explanations named there.
