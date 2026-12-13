# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis B Pre-Registration: 2-Year Treasury Yield Changes (Near-Term Fed-Policy-Expectations Channel) as a Leading Indicator for EUR/USD

**Track:** FX & XAU/USD, pair: **EUR/USD**. **Phase:** 5, trial 2 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and relationship to prior hypotheses

EUR/USD Hypothesis A (`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_A_RESULTS.md`) tested the 10-year Treasury yield
(DGS10) as a leading indicator for EUR/USD and found NOT SUPPORTED — correctly signed on both gates but
underpowered throughout (dev: r=−0.0052, p=0.8100; a 10-day secondary horizon near-miss at p=0.078).

**This is a genuinely distinct hypothesis, not a variant of EUR/USD Hypothesis A** (RESEARCH_RULES.md 0.19): the 2-Year
Treasury yield (DGS2) isolates near-term Fed-policy-rate-expectations content specifically, distinct from
DGS10's blend of near-term policy expectations with longer-run growth/inflation/term-premium content — the same
short-end/long-end channel distinction already tested for USD/JPY (Hypothesis B,
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_B_RESULTS.md`, itself a clean null both gates). Testing the identical
construction on a second, structurally different pair (EUR/USD has no direct carry-trade/BoJ-suppression
mechanism the way USD/JPY does — the ECB, unlike the BoJ over most of this sample, has run an independent,
often-hawkish policy path of its own) is a deliberate cross-pair replication check, not a re-specification of
either prior hypothesis: per RESEARCH_RULES.md 0.12's non-transfer principle, USD/JPY-B's own null result is not
assumed to predict this pair's own result, and this hypothesis is pre-registered fresh, before EUR/USD-B's own
result is known.

## 2. Mechanism, named participant, and sign

**Mechanism**: a rise in the US 2-year Treasury yield reflects the market pricing in a more hawkish near-term
Fed path relative to the ECB's own near-term policy stance. A widening US-vs-Eurozone near-term policy-rate
expectation gap should draw short-term capital toward dollar-denominated instruments and away from
euro-denominated ones, predicting USD strength against EUR — i.e., a **falling** EUR/USD (the euro is the base
currency in this quote convention, so USD strength shows up as a lower EUR/USD price, the mirror of USD/JPY's
own quote convention where USD strength shows up as a *higher* price).

**Named participant**: the same broad short-term, rate-differential-sensitive capital-allocation counterparty
already named in USD/JPY-B, here specifically Eurozone-vs-US short-duration positioning rather than
JPY-vs-US positioning — a distinct capital flow, sharing only the general "rate-differential-sensitive
short-term capital" mechanism type, not the same specific flow.

**Sign, stated in advance**: **negative** (higher DGS2 change → lower EUR/USD forward return) — the opposite
sign from USD/JPY-B's own positive prediction, a direct consequence of the two pairs' opposite USD-quoting
convention (USD/JPY quotes USD as the counter currency; EUR/USD quotes USD as the counter currency too, but
EUR/USD *rises* when EUR strengthens/USD weakens, the reverse of USD/JPY). This sign difference is a mechanical
fact of quoting convention, not a separate empirical claim.

## 3. Construction — frozen, structurally identical to USD/JPY-B and EUR/USD-A except the sign

`yield_change[t] = DGS2[t] - DGS2[t-1]` (FRED series DGS2, already downloaded and verified,
`data/external_macro/fred_dgs2.csv`, reused unmodified from USD/JPY-B — RESEARCH_RULES.md 0.11).
`fwd_return[t+1] = ln(EURUSD_close[t+1]) - ln(EURUSD_close[t])`, identical construction to EUR/USD-A. Same
one-day-lag, no-lookahead reasoning as prior hypotheses (DGS2's own close is known before the FX day's own
close).

## 4. Sample period and split — identical to EUR/USD-A, not re-chosen

Dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31, holdout 2025-01-01→present (reserved, untouched).
Reusing EUR/USD-A's own already-declared split for the same pair is a deliberate consistency choice (RESEARCH_RULES.md
0.19) — a different split chosen specifically for this hypothesis would itself raise a legitimate
multiple-testing concern.

## 5. Statistical test and decision rule — identical structure to prior hypotheses, sign flipped

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**.
Gate 2 (validation block): same construction, same α, run and reported regardless of Gate 1's own outcome for
transparency, but decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy, licenses signal/entry research only).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_EURUSD_B_dgs2_yield_change"`, phase 5, trial 2 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Same scope limitation as every prior hypothesis in this track — raw edge only, no entry timing, no execution
modeling, no cost analysis, no position sizing. A negative result here would not, on its own, prove the
short-end rate-differential channel is dead for EUR/USD — only that this specific 1-day-lag, raw-return
construction does not detect it on this split (0.22's reopening-reason discipline governs any future revisit).
