# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis E Pre-Registration: April Calendar-Month Seasonality

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 5 of the declared 40. **Status:** FROZEN before
any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — genuinely distinct from Hypotheses A-D

Hypotheses A, B, D tested macro-predictor channels (yield differentials, oil); Hypothesis C tested a
risk-sentiment channel. **This hypothesis is the first calendar/seasonality test in this track's Phase 5
work** — a structurally different mechanism family with no shared construction logic with any prior hypothesis
(RESEARCH_RULES.md 0.19).

Sourced from Kathy Lien Research Foundation seed #61 (`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`
§2i): **"April specifically as historically strong for USD/JPY (weak for JPY itself, sourced from a stated
2004-onward chart)."** Per RESEARCH_RULES.md 0.12/0.15, this is a rank-6 hypothesis-generation source only — the
specific claim is tested fresh here on this project's own independently-verified data, never assumed true
because a practitioner cited a chart. A companion claim in the same seed ("April/November specifically as
historically strong months for US equity indices") is explicitly out of scope for this track (equities are
not in this track's instrument universe, RESEARCH_RULES.md 0.24 pt.1) and is not tested here.

## 2. Mechanism, named participant, and sign

**Mechanism**: the seed's own source offers no single decisive causal story (a common property of calendar
anomalies — plausible candidate explanations include Japan's own fiscal-year-end (March 31) portfolio
rebalancing flows spilling into early April, seasonal repatriation flows, or a purely statistical artifact of a
finite historical sample with no true underlying mechanism at all). **This hypothesis is explicitly a weaker,
purely empirical/statistical claim rather than a mechanism-grounded one** — RESEARCH_RULES.md 0.15 states technical and
calendar-pattern claims are "neither auto-rejected nor auto-accepted," held to the same testability/evidence bar
as any other candidate; the absence of a crisp causal story is disclosed honestly here rather than papered over
with a post-hoc-sounding explanation.

**Named participant**: no single, specific counterparty is named — this is disclosed explicitly as a departure
from this track's own general "name the loser" standard (RESEARCH_RULES.md 0.6). A plausible, unconfirmed candidate is
Japanese institutional investors executing fiscal-year-boundary (April 1) portfolio flows, but this is not
asserted as established.

**Sign, stated in advance**: **positive** — USD/JPY's own daily returns during the calendar month of April are
predicted to be higher, on average, than its daily returns during all other months.

## 3. Construction — frozen

For every trading day `t` in the development block, compute the realized daily log return
`daily_ret[t] = ln(close[t]) - ln(close[t-1])`. Partition all daily returns into two groups by the calendar
month of day `t`'s own date: **Group A = April** (`month == 4`), **Group B = all other months** (`month != 4`).
No lookahead concern: a trading day's own calendar month is known with certainty at any point during that
month, unlike an economic data release or yield print.

**Statistical tool**: `block_bootstrap_difference` (`engine/features/significance.py`), NOT
`block_bootstrap_correlation` — this is a difference-of-group-means test (April vs. non-April), not a
predictor-vs-forward-return correlation, a genuinely different test shape from every prior hypothesis in this
track. `block_size=5` for both groups (a trading week), chosen to account for short-range daily-return
autocorrelation without a specific mechanism dictating a different persistence horizon — the same order of
magnitude already used elsewhere in this track's own weekly-horizon tests, disclosed as a judgment call, not a
fitted parameter (RESEARCH_RULES.md 0.5's engineering-judgment category).

## 4. Sample period and split — identical to prior USD/JPY hypotheses, not re-chosen

Dev 2008-01-01→2021-12-31 (14 distinct Aprils), validation 2022-01-01→2024-12-31 (3 distinct Aprils, a small
but honestly-disclosed sample for Gate 2), holdout 2025-01-01→present (reserved, untouched).

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference(April_returns, non_April_returns, block_size_a=5,
block_size_b=5)`, α=0.05, one-tailed positive (April mean > non-April mean).
Gate 2 (validation block): identical construction, run and reported regardless of Gate 1's outcome for
transparency, decisive only if Gate 1 first passes. **Disclosed in advance**: Gate 2's own April sample is only
3 calendar months (validation block spans just 2022-2024), a genuinely small sample for a seasonal claim —
any Gate 2 result, pass or fail, should be read with this small-sample caveat explicit, not silently treated as
equally powered to Gate 1.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy; and, given the small Gate 2 April sample,
  any SUPPORTED disposition here would itself warrant treating this as weaker evidence than a
  correlation-based hypothesis with comparable p-values, disclosed explicitly rather than presented as equally
  strong).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_E_april_seasonality"`, phase 5, trial 5 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No specific
causal mechanism or named loser is asserted (§2, an explicit, disclosed departure from this track's usual
standard, consistent with RESEARCH_RULES.md 0.15's explicit non-auto-rejection of technical/calendar-pattern claims that
lack a crisp story). A SUPPORTED result would establish only a statistical seasonal pattern in this specific
historical sample, not a proven mechanism — RESEARCH_RULES.md 0.7's staleness gate applies with particular force to any
seasonal/calendar finding, since well-known calendar anomalies are a classic case of easily-interpreted public
information that markets have had ample opportunity to price away.
