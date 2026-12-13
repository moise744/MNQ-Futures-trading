# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis K Pre-Registration: XAU/USD (Gold) Prior-Day Return as a Leading Indicator via a Shared Dollar-Weakness/Risk-Sentiment Channel

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 11 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new cross-asset predictor, and the first hypothesis using this track's own XAU/USD corpus for an FX pair

Every prior USD/JPY hypothesis has used either a single macro/rates series (A, B, D, F), a volatility index
(C), a calendar classification (E), positioning data (G, H), or a central-bank-event calendar (I, J). **This is
the first hypothesis in this track to use XAU/USD (spot gold) itself as a predictor for an FX pair** — a
genuinely new mechanism family (cross-asset lead-lag), sourced from the Kathy Lien Research Foundation seed
corpus's own repeated cross-asset framing (gold used as a leading/co-moving signal alongside FX and equity
indices, the general "trade the relative extreme across asset classes" theme documented throughout §2 of
`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`) and directly enabled by this track's own already-owned,
already-verified XAU/USD Dukascopy corpus (2003-present) — no new data acquisition required.

**Explicitly distinguished from a contemporaneous/mechanical relationship, not a lagged forecasting claim,
which this hypothesis is not**: gold (priced in USD) and USD/JPY (a direct USD-strength proxy) are both, to a
first approximation, mechanically related to the same underlying dollar-strength driver on any given day —
dollar weakness pushes gold up and USD/JPY down simultaneously, a same-day co-movement that would say nothing
about genuine forecasting content. **This hypothesis deliberately tests the LAGGED relationship** (does
gold's move on day `t` predict USD/JPY's move on day `t+1`, not day `t`'s own contemporaneous move) — testing
whether a shared dollar-weakness/risk-sentiment theme, once established on one day, tends to persist and
express itself in USD/JPY the following day, a genuine forecasting claim distinct from same-day mechanical
co-movement.

## 2. Mechanism, named participant, and sign

**Mechanism**: gold serves as a leading, liquid, continuously-traded proxy for a broad dollar-weakness/
risk-off theme (declining real yields, geopolitical stress, or general loss of dollar confidence). If such a
theme is genuinely underway, it should also express itself in JPY strength the following day, as the same
broad capital-flow dynamics (unwinding dollar-long/risk-on positions, which includes JPY-funded carry trades)
continue to play out — i.e., gold strength on day `t` predicts USD/JPY weakness (JPY strength) on day `t+1`.

**Named participant**: the same broad macro/momentum-following capital-allocation participant already
implicated in this track's own dollar-index-momentum hypothesis (F) — one who does not fully reprice a
cross-asset dollar-weakness theme within a single trading day, allowing it to continue expressing itself the
following day.

**Sign, stated in advance**: **negative** — gold's positive return on day `t` predicts USD/JPY's negative
return (JPY strengthening) on day `t+1`.

**Disclosed relationship to already-tested hypotheses**: this shares thematic territory with the
risk-sentiment channel (Hypothesis C, VIX, decisively wrong-signed — dollar appeared to be the dominant safe
haven, not JPY) and the dollar-momentum channel (Hypothesis F, DTWEXBGS, a near-miss). Gold is a genuinely
different, non-overlapping instrument from either (not an index, not a volatility measure) — its own result is
not assumed to replicate either prior finding (RESEARCH_RULES.md 0.12).

## 3. Construction — frozen

`gold_ret[t] = ln(XAUUSD_close[t]) − ln(XAUUSD_close[t-1])` (XAU/USD daily close, resampled from this track's
own already-verified 1-minute Dukascopy corpus via `engine/xauusd_corpus.py`). `fwd_return[t+1] =
ln(USDJPY_close[t+1]) − ln(USDJPY_close[t])`, identical target construction to every prior hypothesis in this
track. One-day lag: gold's own close on day `t` is a known fact before USD/JPY's day `t+1` close.

## 4. Sample period and split — identical to prior USD/JPY hypotheses, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31, holdout 2025-01-01→present (reserved, untouched).
Per this track's own standing caution (`reports/FXGOLD_USDJPY_PHASE10_2022_2024_REGIME_CHARACTERIZATION.md`),
any Gate-2-only pass will be read with elevated default skepticism.

## 5. Statistical test and decision rule — identical structure to prior hypotheses

Gate 1 (dev block, primary 1-day horizon): `block_bootstrap_correlation`, α=0.05, one-tailed **negative**.
Gate 2 (validation block): same construction, run and reported regardless of Gate 1's outcome for transparency,
decisive only if Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_K_gold_leadlag_risk_sentiment"`, phase 5, trial 11 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. This
hypothesis does not test XAU/USD's own contemporaneous relationship with USD/JPY (a separate, largely
mechanical question not of research interest here) — only the lagged, forecasting-relevant relationship.
