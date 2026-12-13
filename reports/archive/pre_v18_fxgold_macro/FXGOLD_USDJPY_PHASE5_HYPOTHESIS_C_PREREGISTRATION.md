# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis C Pre-Registration: VIX (Risk-Sentiment) Changes as a Leading Indicator for USD/JPY via the Safe-Haven/Carry-Unwind Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 3 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate — a genuinely distinct mechanism from Hypotheses A/B, not a variant

Hypotheses A and B both tested rate-differential/yield-channel mechanisms (falsified). This hypothesis tests
an entirely different, independently well-documented mechanism family running throughout the Kathy Lien seed
corpus: **JPY as a safe-haven and carry-trade-funding currency**, whose value is driven by shifts in broad
risk sentiment rather than (or in addition to) rate differentials. Directly connects to seed #61 ("USD/JPY as
a carry-trade-funding/margin-liquidation risk-barometer for equities"), the extensively-documented August 2024
yen-carry-unwind episode covered across multiple Kathy Lien transcripts (§2z/§2aa in the Phase 1 report), and
the general risk-on/risk-off framing repeated throughout the corpus. This project's own prior MNQ-track work
(Hypothesis QQQ, `reports/PHASE5_HYPOTHESIS_QQQ_RESULTS.md`) tested the *contagion* direction of this same
broad mechanism family (does sharp yen strengthening predict MNQ weakness) and found it NOT SUPPORTED — a
different claim, on a different instrument, in the opposite causal direction, not reopened or contradicted by
this test (RESEARCH_RULES.md 0.12, 0.22).

## 2. Mechanism, named participant, and sign

**Mechanism**: the VIX (CBOE Volatility Index) is a standard, widely-used proxy for broad market risk
sentiment/fear. Rising risk aversion (VIX spikes) is associated with the unwinding of JPY-funded carry trades
(investors borrowing cheap yen to fund higher-yielding positions elsewhere) and a general flight to perceived
safety, both of which should strengthen the yen — predicting USD/JPY **depreciation** following a VIX
increase. This is the mirror-image, single-variable-proxy version of the same broad mechanism Hypothesis A/B's
own rate-differential story sits within, but operating through a risk-sentiment channel rather than a
rate-differential channel — genuinely distinct causal reasoning, not a re-parameterization.

**Named participant**: a leveraged carry-trade holder (long a higher-yielding asset, short/funded in yen) who
is forced to de-lever and buy back yen when volatility/margin requirements spike — the same broad participant
already named in Hypothesis A/MNQ Hypothesis QQQ, here specifically responding to a volatility/risk-sentiment
trigger rather than a rate-differential trigger.

**Sign, stated in advance**: **negative** — a rise in VIX predicts USD/JPY depreciation (yen strengthening)
over the following period.

## 3. Construction — frozen

`vix_change[t] = VIXCLS[t] - VIXCLS[t-1]` (FRED series VIXCLS, already downloaded,
`data/external_macro/fred_vixcls.csv`, originally fetched for MNQ Hypothesis III — reused per RESEARCH_RULES.md 0.11).
`fwd_return[t+1] = ln(USDJPY_close[t+1]) - ln(USDJPY_close[t])`, identical target construction to Hypotheses
A/B. Same one-day lag, same no-lookahead reasoning (VIX's own close is a known fact before the FX day's own
close).

## 4. Sample period and split — identical to Hypotheses A/B, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31 (includes the 2008 GFC and 2020 COVID crash, two of the largest VIX spikes in the
series' history — genuinely useful regime coverage for this specific mechanism), validation 2022-01-01→
2024-12-31, holdout 2025-01-01→present (reserved, untouched).

## 5. Statistical test and decision rule — identical structure to A/B

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**.
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only
if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_C_vix_risk_sentiment"`, phase 5, trial 3 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing.
