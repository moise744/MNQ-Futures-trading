# MNQ Phase 5 — Hypothesis AAAA: 1-Minute Bollinger/ATR-Stop Reversion, Conditioned on a High-Realized-Volatility Regime

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is a genuinely new hypothesis, not a reinterpretation

**Directly motivated by the just-completed budget-free diagnostic** (`PHASE10_HYPOTHESIS_XXX_CPCV_ROBUSTNESS.md`):
Hypothesis XXX's own already-closed dev-block near-miss (mean=+0.4928pt, p=0.0030, n=14,149) was found to be
**unstable across the dev block's own sub-periods** — CPCV showed only 25.0% of combinatorial paths were
independently significant+material despite 85.7% being positive-signed, and a year-by-year breakdown showed the
effect concentrated almost entirely in **2022** (mean +1.14pt, p=0.006), with 2020 a near-miss and 2021/2023
showing essentially nothing. This mirrors a pattern already independently documented for H_S itself (its own
reversion effect concentrates in specific realized-volatility regimes,
`PHASE6_HYPOTHESIS_S_VOLATILITY_REGIME.md`). **This trial tests directly, rather than assumes, whether adding a
volatility-regime filter — reusing the exact causal, non-lookahead methodology already established for that
H_S analysis — rescues XXX's construction into a stable, tradable edge.** This is a genuinely new hypothesis
under RESEARCH_RULES.md 0.19 (a filter is a new variant, not a free re-interpretation of XXX's own already-closed
result) — not a rescue of a failed test by tuning after seeing results, since the filter's own threshold is
fixed from dev-block-only data before any Gate is evaluated (§2 below), and the underlying signal/stop/hold
construction is XXX's own already-frozen specification, completely unchanged.

**Named loser (0.6)**: unchanged from WWW/XXX — momentum-chasing participants pushing price into a
statistically overextended level. The regime filter adds a second, distinct mechanistic layer: during periods
of elevated realized volatility, price excursions relative to a short rolling mean/band are more likely to
reflect genuine order-flow-driven overshoot (which reverts) rather than a slow, low-volatility grind where a
Bollinger touch may just reflect the band itself being unusually narrow — a plausible, stated reason the
filter might improve entry quality (RESEARCH_RULES.md 0.2's "entry conditions must earn their place" checklist),
consistent with — not invented to match — the diagnostic finding above.

## 2. Data and construction, fixed in advance

**Signal, direction, entry, stop, exit, bet construction: byte-identical to Hypothesis XXX's own already-frozen
specification** (`PHASE5_HYPOTHESIS_XXX_PREREGISTRATION.md`) — 20-period/2-std Bollinger touch, FADE direction,
entry at next bar's open, 1.5×ATR(20) stop, 10-minute time exit, RTH-only, genuinely sequential.

**The one addition (the regime filter)**:
- **Realized-volatility measure**: reusing H_S's own already-established methodology verbatim
  (`phase6_hypothesis_s_volatility_regime.py`) — daily-bar close-to-close point changes, 20-trading-day rolling
  standard deviation, **causally lagged by one full day** (the trading day's own regime classification uses
  only the prior day's already-known trailing volatility — no lookahead into the still-unfolding session).
- **Threshold, frozen from dev-block-only data**: the **median** of this causal realized-volatility measure
  across the dev block (2020-2023) is computed once and frozen as a fixed numeric value — a standard,
  non-arbitrary median split (not a percentile chosen to isolate 2022 specifically, which would risk curve-
  fitting the filter to the exact diagnostic finding that motivated this trial).
- **Regime gate**: a 1-minute trade signal is only counted if its own trading day's causal realized-volatility
  value is **at or above** the frozen dev-block median — i.e., only "high-vol regime" days contribute
  qualifying trades. The same frozen numeric threshold (not re-computed within the validation block) is applied
  unchanged to the validation block, avoiding any look-ahead or re-fitting.
- **Split**: dev block 2020-2023, validation block 2024. The 2025 one-shot holdout remains permanently spent
  and is not touched here.

## 3. Decision rule

Binary signal, no threshold to freeze beyond the two already-fixed, non-tuned values above (Bollinger
touch/ATR multiplier from XXX; the median-split volatility threshold, frozen from dev-block-only data).

**Gate 1 (dev block, regime-filtered subset)**: block-bootstrap mean of the qualifying (sequential) trade
returns — must be POSITIVE and p<0.05.

**Gate 2 (dev block, regime-filtered subset)**: the same sequential mean, additionally required to clear this
family's own **0.5-point** materiality floor.

**Gate 3 (validation block, 2024, same frozen filter)**: same construction, tested fresh on 2024 — mean must be
POSITIVE and p<0.05.

SUPPORTED only if all three gates pass. **This is explicitly not expected to trivially pass merely because it
was motivated by an already-observed pattern** — the filter is applied mechanically with a fixed, non-tuned
threshold, and 2024 (a year not examined in the CPCV/year-breakdown diagnostic that motivated this trial) is a
genuine out-of-sample test of whether the regime-conditioning idea itself generalizes, not merely whether it
reproduces the 2022 pattern that inspired it.

## 4. Variant budget

MNQ trial, spending 1 of 2 remaining. MNQ track: 103/105 before this trial, 104/105 after.
