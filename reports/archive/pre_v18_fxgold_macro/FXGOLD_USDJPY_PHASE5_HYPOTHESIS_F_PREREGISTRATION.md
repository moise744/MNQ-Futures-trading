# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis F Pre-Registration: Broad Dollar Index (DTWEXBGS) Momentum/Persistence

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 6 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — genuinely distinct from Hypotheses A-E

Hypotheses A/B tested rate-differential channels (10yr/2yr Treasury yields); C tested risk-sentiment (VIX); D
tested a terms-of-trade channel (oil); E tested calendar seasonality. **This hypothesis tests a self-referential
dollar-momentum/persistence mechanism**: does a broad measure of the US dollar's own recent directional move
predict its continuation, independent of any specific macro driver? Genuinely distinct construction and claim
from every prior hypothesis (RESEARCH_RULES.md 0.19) — this is not "what causes the dollar to move" (the other five
hypotheses' shared framing) but "does the dollar's own recent move persist."

**Data source**: FRED series `DTWEXBGS` (Nominal Broad U.S. Dollar Index), already downloaded and verified —
`data/external_macro/fred_dtwexbgs.csv`, originally fetched for the MNQ track's own Hypothesis JJJ (dollar
strength as an MNQ leading indicator, `reports/MNQ_JJJ_DOLLAR_STRENGTH_FINAL_REPORT.md`). **Reused per RESEARCH_RULES.md
0.11 as a data source only** — MNQ's own JJJ finding (originally reported SUPPORTED, then corrected to NOT
VIABLE for execution reasons unrelated to the underlying correlation, `reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_
SEQUENTIAL_BACKTEST_CORRECTION.md`) is never assumed to transfer to this pair or this claim (RESEARCH_RULES.md 0.12's
non-transfer principle) — different instrument, different asset class, different specific claim (JJJ tested
dollar strength predicting MNQ's *equity-index* return; this tests dollar strength predicting *its own*
continuation in a currency pair it is itself a component of).

**A disclosed construction caveat, stated explicitly in advance**: DTWEXBGS is a weighted basket of major
foreign currencies against the dollar, and the Japanese yen is one of its component currencies (a smaller
weight than the euro, but non-zero). This creates unavoidable definitional overlap between the predictor and
the target, not full circularity — the 1-day lag (yesterday's DTWEXBGS change predicting tomorrow's USD/JPY
return) tests genuine day-over-day persistence, not a same-day mechanical relationship, but the partial
component overlap should be kept in mind when interpreting any result, and is disclosed here rather than
discovered only in the results write-up.

## 2. Mechanism, named participant, and sign

**Mechanism**: broad-based dollar strength (a composite measure less noisy than any single bilateral pair) may
reflect a persistent capital-flow trend (e.g., ongoing institutional rebalancing, a sustained risk-appetite
shift, or a a slow-moving macro narrative) that continues to express itself over the following trading day,
rather than fully reversing or stalling instantly. This is a momentum/trend-persistence claim, distinct from
every mean-reversion-flavored candidate already tested in this track.

**Named participant**: momentum/trend-following capital that reacts to and reinforces an already-established
directional move (e.g., systematic trend-following funds, or slower discretionary participants who confirm a
trend only after it has already begun) — a different counterparty type from the immediate-repricing arbitrageur
implicitly named in the rate-differential hypotheses.

**Sign, stated in advance**: **positive** — broad dollar strength on day `t` predicts USD/JPY appreciation
(dollar continuing to strengthen against yen specifically) on day `t+1`.

## 3. Construction — frozen

`dxy_change[t] = DTWEXBGS[t] - DTWEXBGS[t-1]`. `fwd_return[t+1] = ln(USDJPY_close[t+1]) - ln(USDJPY_close[t])`,
identical target construction to every prior hypothesis in this track. Same one-day lag, same no-lookahead
reasoning (DTWEXBGS's own daily print is a known fact before the following FX trading day's own close).

## 4. Sample period and split — identical to prior USD/JPY hypotheses, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31, holdout 2025-01-01→present (reserved, untouched).
**Per the standing track-wide caution established in the immediately-preceding Phase 10 diagnostic**
(`reports/FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`, confirming 2022-2024 is a genuine
statistical outlier in USD/JPY's own history), any Gate-2-only "pass" here will be read with elevated default
skepticism, not treated as comparably strong evidence to a Gate-1 pass — the dev block remains this hypothesis's
own decisive test.

## 5. Statistical test and decision rule — identical structure to prior hypotheses

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **positive**.
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy; and given DTWEXBGS's own partial
  JPY-component overlap disclosed in §1, any SUPPORTED disposition here would warrant a follow-up check using a
  JPY-excluded dollar index, if one is easily available, before being treated as fully clean evidence).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_F_dtwexbgs_momentum"`, phase 5, trial 6 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. Per §1/§5,
any SUPPORTED result would carry a disclosed, not-yet-resolved partial-circularity caveat from DTWEXBGS's own
JPY component weight.
