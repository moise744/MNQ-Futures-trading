# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis C Pre-Registration: VIX (Risk-Sentiment) Changes as a Leading Indicator for EUR/USD via the Risk-Currency/Safe-Haven-Demand Channel

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 3 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to prior hypotheses

EUR/USD Hypotheses A and B both tested rate-differential/yield-channel mechanisms (10-year and 2-year Treasury
yields respectively, both NOT SUPPORTED). This hypothesis tests the same risk-sentiment/VIX channel already
tested for USD/JPY (Hypothesis C, `reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_C_RESULTS.md`) — a genuinely
distinct mechanism family from either prior EUR/USD hypothesis, not a variant (RESEARCH_RULES.md 0.19).

**Why this is a well-motivated, and not merely a mechanical, cross-pair repeat**: USD/JPY-C found a decisive,
highly significant WRONG-SIGNED development-block result (VIX up → USD/JPY UP, i.e. dollar strengthening
against yen during risk-off episodes, the opposite of the classic "yen is the safe haven" prediction) — and
disclosed a plausible, unproven explanation that the US dollar itself may be the dominant flight-to-safety
currency across much of the 2008-2021 window, competing with or dominating JPY's own safe-haven role. **This
hypothesis is a genuinely different test of a related question, not a re-specification of USD/JPY-C** (0.7): for
EUR/USD, both the conventional view (EUR is a growth-sensitive, comparatively higher-beta "risk currency" with
no strong safe-haven narrative of its own) and the "USD as dominant safe haven" explanation predict the **same**
sign here — unlike JPY, where the two competing stories predicted opposite signs. **This test is explicitly
disclosed in advance as unable to disambiguate between those two explanations** (§2 below) — its value is
narrower: it checks whether the risk-sentiment channel has any detectable directional predictive content for
EUR/USD at all, a necessary (not sufficient) precondition before any future hypothesis could try to separate
"EUR is a risk currency" from "USD is a safe haven" as competing explanations.

## 2. Mechanism, named participant, and sign — and an explicit disambiguation caveat

**Mechanism**: the VIX is a standard proxy for broad market risk sentiment/fear. Rising risk aversion is
associated with deleveraging out of higher-beta, growth-sensitive assets and currencies (the euro among them)
and into perceived safe havens — under the conventional view, primarily the US dollar itself (rather than the
euro, which has no comparable safe-haven demand). This predicts EUR/USD **depreciation** (USD strengthening
against EUR) following a VIX increase.

**Disambiguation caveat, stated explicitly in advance**: this predicted sign is identical whether the
underlying reason is "EUR is a risk-sensitive currency that gets sold in a flight to safety" or "USD is the
dominant safe-haven currency that gets bought regardless of which currency is on the other side of the pair" —
both mechanisms predict EUR/USD falls when VIX rises. **A SUPPORTED result here would therefore not, on its
own, resolve which explanation is correct** — it would only establish that the risk-sentiment channel has
real directional content for this pair, consistent with (but not proof of) either story. Distinguishing the two
would require a different design (e.g., comparing EUR/USD's own VIX-sensitivity to a genuinely safe-haven
currency pair's own sensitivity, or a multi-currency regression) — not attempted here, and named as a future
candidate only if this raw test itself shows something worth refining (0.7).

**Named participant**: the same broad deleveraging/flight-to-quality participant already named in USD/JPY-C,
here reducing EUR exposure (long-EUR carry or risk positions) rather than JPY-funded carry exposure
specifically.

**Sign, stated in advance**: **negative** (VIX up → EUR/USD forward return down).

## 3. Construction — frozen, structurally identical to USD/JPY-C except the pair

`vix_change[t] = VIXCLS[t] - VIXCLS[t-1]` (FRED series VIXCLS, already downloaded and verified,
`data/external_macro/fred_vixcls.csv`, reused unmodified from USD/JPY-C — RESEARCH_RULES.md 0.11).
`fwd_return[t+1] = ln(EURUSD_close[t+1]) - ln(EURUSD_close[t])`, identical construction to EUR/USD-A/B. Same
one-day-lag, no-lookahead reasoning as every prior hypothesis in this track.

## 4. Sample period and split — identical to EUR/USD-A/B, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31 (includes the 2008 GFC and 2020 COVID crash, two of the largest VIX spikes in the
series' history), validation 2022-01-01→2024-12-31, holdout 2025-01-01→present (reserved, untouched).

## 5. Statistical test and decision rule — identical structure to prior hypotheses

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**.
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome, decisive only
if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy, licenses signal/entry research only, and
  per §2's caveat, does not itself distinguish the "EUR is risky" from "USD is a safe haven" explanations).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_C_vix_risk_sentiment"`, phase 5, trial 3 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Per §2, a
SUPPORTED result would not distinguish between the two competing causal explanations named there.
