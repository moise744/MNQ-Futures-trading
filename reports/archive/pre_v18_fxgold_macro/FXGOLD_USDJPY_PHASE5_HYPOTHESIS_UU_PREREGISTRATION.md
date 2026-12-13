# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis UU Pre-Registration: VIX Level vs. USD/JPY's Own Forward Daily Range — Cross-Asset Volatility-Spillover Magnitude Test

**Status: PRE-REGISTERED, BEFORE ANY RESULT IS COMPUTED.** Fixed before
`scripts/phase5_hypothesis_fxgold_usdjpy_uu_vix_forward_range.py` is run. Neither the development nor the
validation block has been examined.

## Background — a deliberate strategic pivot, not a further sweep of the same construction type

Every one of this track's 33 already-closed NOT SUPPORTED hypotheses (and the 6 more this stretch: OO/PP/QQ/
RR/SS/TT) has tested the same underlying question shape: **does predictor X predict which DIRECTION USD/JPY
moves next.** That is the single hardest question in a liquid, closely-watched market — genuine, tradable,
linear direction signals are exactly the kind that get arbitraged away fastest, and this track's own
consistently null results across dozens of well-motivated macro predictors are honest evidence of that, not a
process failure.

**This trial deliberately asks a structurally different question: does predictor X predict how MUCH USD/JPY
moves — a magnitude/volatility-forecasting question, not a direction question.** This is directly modeled on
the single most reliable, repeatedly-validated finding pattern across this project's ENTIRE history on either
track: the MNQ track's own VIX/VXN/GEX forward-range family (Hypotheses XXXX/AAAAA/BBBBB/RRRRRR, all ★
SUPPORTED ★, several with 100% combinatorial robustness) and this very track's own one FX success
(USD/JPY-I, FOMC meeting-tier, itself an event-MAGNITUDE test, not a direction test). Magnitude/volatility
questions have a structurally different, more tractable answer than direction questions: volatility clustering
and cross-asset volatility spillover are among the most robust, well-documented stylized facts in financial
econometrics (the entire ARCH/GARCH literature), unlike directional predictability.

**Novelty (RESEARCH_RULES.md 0.19/0.22)**: VIX was already tested against USD/JPY as a DIRECTION predictor (Hypothesis
C, NOT SUPPORTED, decisively wrong-signed). This trial tests a **structurally different target variable**
(forward daily RANGE, not forward DIRECTION) — a genuinely new hypothesis per 0.19's own explicit standard
("a conceptual or structural change... is a new hypothesis variant"), not a re-test of C. Confirmed via
full-text log search that no prior USD/JPY hypothesis has ever used a continuous predictor against forward
range/volatility (every existing "magnitude" hypothesis on this pair — O/P/S/GG — is an event-day-vs-ordinary-
day group comparison, not a continuous forecast).

## Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

VIX reflects broad, cross-asset risk appetite and expected volatility. USD/JPY specifically is structurally
exposed to global risk-sentiment swings via the yen's own well-documented role as both a carry-trade funding
currency and a safe-haven currency (this track's own already-extensively-documented, if directionally
inconsistent, safe-haven literature — Hypotheses C/Z/AA/BB) — elevated VIX plausibly reflects conditions
(carry-trade unwind risk, cross-asset deleveraging) that mechanically produce LARGER USD/JPY price swings,
regardless of which direction those swings ultimately resolve in. Named loser: a trader sizing USD/JPY
positions or setting stops without accounting for elevated cross-asset volatility, who is structurally more
likely to be stopped out or under-hedged during a genuine volatility-spillover episode.

## Data

`data/external_macro/fred_vixcls.csv` (already owned — RESEARCH_RULES.md 0.11 reuse) + USD/JPY's own 1-minute
Dukascopy corpus (`engine.fx_corpus`), resampled to daily range (high−low, matching this track's own daily-
resolution conventions).

## Construction

Mirrors MNQ's own already-SUPPORTED Hypothesis XXXX construction exactly (RESEARCH_RULES.md 0.11): VIX close on day t
(z-scored using DEV-BLOCK-ONLY mean/std, frozen before validation is touched) regressed (OLS) against USD/JPY's
own forward daily range on the next available trading day. Predicted: coefficient POSITIVE and p < 0.05.

## Decision Rule (frozen, two gates)

- **Gate 1** (dev block, 2008-2021): VIX coefficient POSITIVE and p < 0.05.
- **Gate 2** (validation block, 2022-2024): VIX coefficient POSITIVE and p < 0.05 (only reached if Gate 1
  passes, matching this track's own established two-gate discipline for OLS-regression constructions).
- **Overall**: SUPPORTED only if both gates pass.

## Novelty (RESEARCH_RULES.md 0.19/0.22)

Genuinely new — a structurally different target variable (forward range, not forward direction) from
Hypothesis C's own already-closed VIX/direction test. Not a reopening of C.
