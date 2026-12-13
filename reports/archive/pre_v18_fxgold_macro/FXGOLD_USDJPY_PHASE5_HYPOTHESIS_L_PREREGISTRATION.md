# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis L Pre-Registration: Extreme Single-Day Move Reversal

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 12 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new predictor TYPE, price action itself, not an external series

Every prior USD/JPY hypothesis has used an external series as its predictor (a macro/rates series, a
volatility index, gold, positioning data, a calendar event). **This is the first hypothesis in this track
using USD/JPY's own price action as the predictor** — a genuinely new mechanism family and construction type.

Sourced from Kathy Lien Research Foundation seed #69's own currency-intervention detection-and-trading
playbook (`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`, round 66): a described **two-phase
structural model** for large, fast USD/JPY moves — a sharp initial move, then a partial retrace — with a
specific historical precedent (the October 2022 Bank of Japan intervention episode) named explicitly as the
motivating example. **This hypothesis deliberately generalizes beyond literal intervention detection**: rather
than attempting to identify specific verified intervention events (which would require an external, currently
unowned event-date source, disclosed here rather than assumed), it tests the seed's own broader underlying
claim directly on price action alone — that unusually large, fast single-day moves (whatever their cause:
intervention, a news shock, a liquidity air-pocket, forced deleveraging) tend to partially reverse over the
following days, distinct from an ordinary, non-extreme day's own price behavior.

## 2. Mechanism, named participant, and sign

**Mechanism**: an unusually large single-day move often reflects a genuine overshoot beyond what the
underlying information justifies — driven by forced/urgent execution (stop-outs, margin calls, intervention-
driven one-sided liquidity provision, or a genuine news overreaction) rather than a considered, sustainable
repricing. As the immediate liquidity/urgency pressure passes and slower, valuation-oriented participants
re-enter, some fraction of the extreme move is expected to reverse over the following days.

**Named participant**: the same broad forced/urgent-liquidity counterparty already implicated throughout this
track's own reversal-flavored hypotheses (the crowded-positioning cohort in the COT-positioning family, G/H) —
here specifically whichever participant was forced to transact at the extreme, unfavorable price during the
initial move itself, later reversed by valuation-driven capital returning.

**Sign, stated in advance**: **negative** — an extreme day's own signed return (conditional on being in the
extreme-magnitude tail) is predicted to correlate negatively with the subsequent 5-day forward return (a large
up day predicts partial reversal down; a large down day predicts partial reversal up).

## 3. Construction — frozen

For every trading day `t`, compute `daily_ret[t] = ln(close[t]) − ln(close[t-1])`. **Threshold, frozen from
development-block data only, applied unchanged to validation** (the same train/test threshold discipline
already used in this track's own Hypothesis H, |z|>2): the 99th percentile of `|daily_ret|` across the
development block, computed once and reused as a fixed absolute-return cutoff for both blocks — a day
qualifies if `|daily_ret[t]|` exceeds this frozen threshold. For each qualifying day, compute
`fwd_ret_5d[t] = ln(close[t+5]) − ln(close[t])` (5 trading days forward from the extreme day's own close).
**Predictor**: the extreme day's own signed `daily_ret[t]`. **Target**: `fwd_ret_5d[t]`.

## 4. Sample period and split — identical to prior USD/JPY hypotheses, not re-chosen (0.19 consistency)

Dev 2008-01-01→2021-12-31, validation 2022-01-01→2024-12-31 (a period that includes the actual, well-documented
September/October 2022 BoJ intervention episodes — genuinely relevant, not cherry-picked, since this window
was already this track's own standard validation block before this hypothesis was designed), holdout
2025-01-01→present (reserved, untouched).

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_correlation` between the extreme day's own signed return and its
`fwd_ret_5d`, α=0.05, one-tailed **negative**. Gate 2 (validation block): same construction, same
dev-block-frozen threshold, run and reported regardless of Gate 1's outcome for transparency, decisive only if
Gate 1 first passes.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy; note explicitly that qualifying days are,
  by construction, rare — roughly 1% of trading days — so both gates' own sample sizes will likely be modest,
  reported and discussed honestly regardless of outcome).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_L_extreme_move_reversal"`, phase 5, trial 12 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. This
hypothesis does NOT claim to identify actual central-bank intervention events specifically — it tests the
broader, generalized "extreme move reversal" claim the seed's own playbook implies, disclosed as a
generalization rather than a literal intervention-detection test.
