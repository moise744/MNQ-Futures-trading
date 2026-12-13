# XAU/USD Phase 5 — Hypothesis H51 Pre-Registration: Gold's Own Realized Range Predicts Its Own Forward Range

**Status: frozen BEFORE any real-data result is computed (RESEARCH_RULES.md 0.7/0.20).** Direct follow-up to H50
(GVZ → forward range, ★ SUPPORTED ★), mirroring the MNQ track's own established AAAAA→BBBBB sequence (MNQ's
own trailing range as a standalone predictor, then combined with VIX in a joint model) — this is the "own
history" half of that pattern, tested here for the first time on XAU/USD.

## 1. Novelty check (RESEARCH_RULES.md 0.22)

Searched all of H1-H50's own results files for "trailing range," "volatility persistence," "range
autocorrelation," "GARCH," or "volatility clustering" — no match. No prior XAU/USD hypothesis tests whether
gold's own realized range on one day predicts its own realized range the next. This is the single most
classic volatility-clustering/ARCH-style stylized fact in financial time series (0.6's "well-established
literature effect" category, alongside H3's 12-month momentum and H9's turn-of-month, both of which failed to
replicate on XAU/USD despite strong general support — this hypothesis is held to the same falsification-first
standard, not assumed to work merely because it is well-precedented elsewhere).

## 2. Mechanism (RESEARCH_RULES.md 0.6)

Volatility clustering — periods of large price moves tend to be followed by further periods of large moves,
and calm periods by further calm — is one of the most robustly documented stylized facts across nearly every
liquid financial market (the empirical basis of the entire ARCH/GARCH modeling literature). The proposed
mechanism: a genuinely volatile trading day reflects an underlying information/uncertainty regime (an active
macro theme, elevated participation, unresolved news) that does not typically resolve within a single day —
the same regime is more likely than not to still be operative the following day, producing continued elevated
range. **Named loser**: a trader or risk manager who assumes each day's volatility is drawn independently
from the same fixed distribution (e.g., sizing a stop or position using a long-run average range) even
immediately following an unusually large move, when the immediately-preceding day's own range already carries
real information about the next day's likely range.

## 3. Construction — the raw edge test (RESEARCH_RULES.md 0.2), no entry/execution layer

- **Predictor**: gold's own realized range (daily high − low) on trading day *t*.
- **Target**: gold's own realized range on the immediately following trading day, *t+1*.
- **Data**: canonical Dukascopy M1 corpus, resampled to daily via `engine.xauusd_corpus.resample(df, "1D")`
  (identical convention to H21, H37, and H50). No GVZ or any external series needed — the FULL dev block is
  usable (no data-availability restriction, unlike H50).
- **Test**: `block_bootstrap_correlation`, matching this track's own established methodology.
- **Predicted sign: positive.**

## 4. Decision rule (frozen, two-gate)

- **Gate 1 (dev, 2003-05-05 → 2018-12-31, this track's own full established dev block)**: correlation must be
  positive AND p < 0.05.
- **Gate 2 (validation, 2019-01-01 → 2022-12-31, genuinely blind)**: correlation must be positive AND p < 0.05.
- Both gates required for SUPPORTED. Holdout (2023-01-01 → 2026-08-07) untouched, exactly as this track's
  standing discipline requires.

## 5. What this licenses if SUPPORTED

A validated raw EDGE (magnitude-persistence) finding, genuinely incremental over H50 only if a joint-model
check (a distinct, separately-logged future hypothesis, not performed in this same trial per RESEARCH_RULES.md 0.19)
confirms both predictors remain independently significant net of each other — exactly the discipline already
applied on the MNQ track before proposing its own analogous joint model (H_BBBBB). Not assumed here.

## 6. Self-test plan

A synthetic panel with a known exact range_t → range_(t+1) relationship, verifying the join is lagged by
exactly one trading day (never contemporaneous) and the correlation recovers the exact synthetic value.
