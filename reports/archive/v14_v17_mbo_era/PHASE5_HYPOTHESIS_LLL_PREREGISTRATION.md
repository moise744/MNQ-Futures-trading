# MNQ Phase 5 — Hypothesis LLL: WTI Crude Oil as an Inflation/Stagflation-Risk Signal for MNQ

**Status: pre-registered, frozen before any result is computed. Gate 2's own decision-rule computation is
built SEQUENTIALLY (non-overlapping bets) from the start, per this session's own corrected methodology
(`reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_SEQUENTIAL_BACKTEST_CORRECTION.md`) — not the flawed pooled
construction used earlier this session.**

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

A sharp rise in WTI crude oil reflects rising input-cost/energy-cost pressure and is a classic leading
indicator of inflationary or stagflationary risk. This connects to, but is genuinely distinct from, the
already-established "shared real-yield/inflation channel" this session found evidence for (KKK's own gold
correlation, the FFF/GGG/HHH rates-channel family) — oil carries direct information about input costs and
supply-side inflation pressure that yields and gold do not fully capture, and has never been tested as a
direct MNQ signal (checked: does not duplicate any prior hypothesis in this project's history). Predicted
**negative** correlation, mirroring KKK's own sign convention: rising oil (inflation/stagflation risk) →
short MNQ; falling oil → long MNQ.

**Named loser**: the same timing-based/estimate-lag story as this session's other macro-channel candidates —
analysts and systematic strategies slow to reprice growth-stock valuations for a same-day energy-cost/
inflation-risk shift.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: "oil spikes pressure growth stocks via inflation fears" is
a known market narrative — tested with full rigor, not assumed.

## 2. Construction, fixed in advance

- **Signal**: WTI crude oil (`fred_dcoilwtico.csv`, already owned) daily change. **Magnitude-thresholded from
  the start** (top-quartile of dev-block |oil_change|, a single frozen quantile, not re-derived) — chosen
  deliberately to keep signal density low enough to limit position-overlap risk, learning directly from this
  session's own JJJ/H47 correction.
- **Direction**: `-sign(oil_change)`.
- **Data/split**: dev block 2020-2023, validation block 2024, identical convention to every prior trial this
  session. 2025 holdout untouched.

## 3. Decision rule — Gate 2 computed SEQUENTIALLY, not pooled

**Gate 1 (dev block)**: block-bootstrap correlation(oil_change, mnq_return) on the qualifying subset — must be
NEGATIVE and p<0.05. (Correlation testing is unaffected by the pooled/sequential distinction — this gate is
unchanged from prior trials.)

**Gate 2 (dev block) — CORRECTED METHODOLOGY**: mean edge computed on a **genuinely sequential, non-
overlapping trade sample** — matching H_S's own already-correct `MIN_GAP` approach: iterate qualifying days in
order; a new trade is only added if it starts at least 1 trading day (the hold period) after the previous
selected trade's own exit. Report this sequential mean edge against the 2.0pt materiality floor — NOT the
pooled/parallel figure.

**Gate 3 (validation block)**: same construction (frozen threshold, sequential Gate 2), tested fresh on 2024.

SUPPORTED only if all three gates pass, using the corrected sequential Gate 2 throughout.

## 4. Variant budget

MNQ trial, spending 1 of 7 remaining. MNQ track: 88/95 before this trial, 89/95 after.
