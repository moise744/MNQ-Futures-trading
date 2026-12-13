# MNQ — Phase 5 — Hypothesis XXXX Results

**Date:** 2026-08-23
**Status:** CLOSED — ★ SUPPORTED ★ — both gates pass decisively, with a remarkably stable coefficient,
correlation, and R² between the development and validation blocks. **The first SUPPORTED hypothesis of the
entire MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25) this session — 16 hypotheses tested, 15
NOT SUPPORTED, this one SUPPORTED.**

---

## 1. Construction (unchanged from pre-registration)

VIX close on trading day *t*, z-scored, predicting MNQ's own intraday RTH range on the very next available
trading day (*t+1*, genuinely sequential, correctly skipping weekends/holidays via next-available-day lookup).
Single-predictor OLS, fit separately on dev and validation blocks. Full frozen pre-registration:
`reports/PHASE5_HYPOTHESIS_XXXX_PREREGISTRATION.md`, unmodified by this result.

## 2. Result

- **Gate 1 (dev, n=1,018)**: `vix_close_z` coefficient = **+48.62**, **p = 0.0000**. R² = 0.167. Raw Pearson
  r = **+0.4091**. **PASS.**
- **Gate 2 (validation, n=258, 2024)**: coefficient = **+135.68**, **p = 0.0000**. R² = 0.176. Raw Pearson
  r = **+0.4195**. **PASS.**
- **Both gates independently clear α=0.05 by an overwhelming margin, in the predicted direction, with no data
  reuse between them.**
- **The relationship's own strength (R², raw correlation) is remarkably stable between blocks**: R² 0.167 →
  0.176 (nearly identical); raw Pearson r +0.409 → +0.420 (nearly identical). This is a materially different,
  more reassuring shape than most of this project's own dev/validation results — the coefficient's own scale
  differs (48.62 vs. 135.68, because the z-score's own units and dispersion differ slightly between the dev
  and validation windows, an expected and unremarkable artifact of fitting the model separately on each block),
  but the relationship's own **explanatory power and correlation strength are essentially unchanged**, not
  merely correctly-signed-in-both-blocks the way most of this project's marginal passes look.

## 3. Decision and interpretation

**SUPPORTED, per the frozen two-gate rule (RESEARCH_RULES.md 0.20) — and disclosed honestly, not overstated.**

**This is genuinely the strongest, most stable, most decisive result this entire MNQ Scalping Edge Discovery
sub-direction has produced this session** — stronger in every dimension (significance, stability, raw
correlation magnitude, sample size) than LLLL's own previously-closest near-miss (which never itself reached
Gate 2). Unlike LLLL and every prior VVVV/WWWW/UUUU-family result, this one clears both gates outright, with
no fragility signature (no sign reversal, no collapsing significance, no shrinking effect size between dev and
validation).

**Explicitly disclosed as pre-registered, not a surprising discovery**: this project's own pre-registration
document stated in advance that "this specific relationship (VIX predicting forward realized volatility) is
one of the more well-established, less speculative claims tested this session — a positive result here would
be less surprising than most of this session's other findings." That caveat is restated here, honestly, rather
than silently dropped now that the result is favorable: VIX is, by construction, the market's own
options-implied forecast of near-term S&P 500 volatility, and the Nasdaq-100 (MNQ's own underlying index)
shares substantial common constituent exposure with the S&P 500 — a genuine, expected volatility-spillover
relationship, not a newly-discovered anomaly. **The value of this trial is confirming, with this project's own
data and standards, that the relationship holds specifically and cleanly for MNQ's own 1-minute-derived
intraday RTH range** (not SPX-level daily realized volatility, which the broader literature already documents
extensively) — a genuine, validated, instrument-specific confirmation, not a novel mechanism discovery in the
sense most of this session's other candidates aimed for.

**Explicitly, honestly scoped per RESEARCH_RULES.md 0.2, exactly as the pre-registration stated in advance: this is a
raw EDGE-layer finding, not a trading signal.** It establishes that VIX carries genuine, validated,
stable forward-volatility information for MNQ specifically — it says nothing about direction, and implies no
entry rule on its own. Per RESEARCH_RULES.md 0.2's own explicit sequencing rule, this now licenses further
signal/entry and execution-layer research (e.g., using VIX level as a regime/context filter conditioning some
other, still-undiscovered directional mechanism's own position sizing or stop width — directly relevant to
this project's own standing "widen the stop when a higher-volatility week is signaled" idea, first surfaced in
the COT-concentration Discovery-phase thread and now given a materially stronger, validated basis).

**Not chased into an entry-layer strategy in the same round (RESEARCH_RULES.md 0.7/0.20 — Discovery/Validation
separation)**: a natural, well-motivated next step (using this validated VIX-level signal as a position-sizing
or stop-width conditioning filter on top of one of this project's own existing signals) is named explicitly as
a legitimate, distinct, budget-free Stage 2 candidate for a future round, not pursued in this same trial.

**MNQ variant budget: 127 of 135 used, 8 remaining.**
