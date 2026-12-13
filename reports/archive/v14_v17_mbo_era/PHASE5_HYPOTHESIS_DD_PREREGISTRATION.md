# Phase 5 — Hypothesis DD: Mechanism Development + Pre-Registration
## Cross-Asset Correlation Regime Conditions MNQ's Own Multi-Day Momentum

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** Second
new MNQ hypothesis under the v17.4-raised 75-trial budget.

## 0. Why this candidate, and why it is not a near-duplicate of anything already closed

Checked explicitly against the full existing record (formal Phase 5 roster A-CC plus ~62 informal
`*_EVIDENCE_GATHERING.md` Discovery-stage docs) before proceeding:
- **Day-type momentum** (`DAY_TYPE_MOMENTUM_EVIDENCE_GATHERING.md`, disconfirmed wrong-signed): its regime signal
  is an Initial-Balance-range trend-day classification, entirely intraday-session-internal. This candidate's
  regime signal is **cross-asset rolling correlation** — a structurally different input, not a re-parameterization.
- **MA-stretch mean reversion** (Kevin Davey candidate, tested and closed): an unconditional
  distance-from-moving-average reversion signal. This candidate tests **momentum, not reversion**, and is
  conditional on a regime, not unconditional.
- **Hypothesis Y** (weekly return autocorrelation, falsified): plain unconditional week-over-week reversal, no
  regime conditioning, no cross-asset input.
- **The exhausted ADX/VIX/gap-magnitude-gates-ORB/momentum/VWAP-reversion grid** (8/9 combinations, all null):
  uses ADX, VIX, or gap-magnitude as its regime signal and intraday ORB/half-hour-momentum/VWAP-reversion as its
  execution leg. This candidate uses **neither** — its regime signal is cross-asset correlation (never used as
  an HTF gate in this project before) and its target is **multi-day momentum**, not an intraday execution
  trigger.
- **SMH lead-lag** (Template A daily external-signal, already tested): uses SMH's own **return level** as a
  direct predictive signal for MNQ. This candidate uses SMH only as **one of three inputs to a correlation
  statistic** (a co-movement measure, not a directional signal in its own right) — SMH's own level/direction is
  never used as the predictor here, avoiding reuse of an already-tested construction.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

When MNQ's rolling correlation with a basket of related risk assets (SMH semiconductors, Nikkei 225, DAX — three
already-available, geographically/sector-diversified proxies, chosen for diversification breadth, not for any
one's own individual correlation with MNQ) is **elevated**, this reflects a systemic, macro-driven regime: price
moves are more likely propagated by broad, correlated institutional/systematic flows rather than MNQ-idiosyncratic
noise. Under this regime, a recent directional move (momentum) is more likely genuine information still working
through the market, and should continue. When correlation is **unusually low** (a correlation-breakdown,
idiosyncratic regime), a directional move is more likely local noise or an MNQ-specific overreaction lacking
broader confirmation, and momentum should be weaker or absent. **Named loser**: participants applying a fixed
momentum-following approach regardless of the prevailing correlation regime, when the regime itself determines
whether the market currently supports directional continuation.

## 2. Timeframe justification (RESEARCH_RULES.md 0.16 compatibility check)

- **Regime signal timeframe: 20 trading days (~1 calendar month)**, a standard, commonly-used rolling window for
  correlation estimation in the cross-asset literature — not tuned to this test's own results.
- **Momentum/target timeframe: 5 trading days**, matching H_S's own established horizon convention for direct
  comparability, symmetric lookback/lookforward (a standard, non-arbitrary choice, not optimized).
- This is explicitly a **daily/multi-day-horizon mechanism**, per the owner's own standing instruction that not
  every hypothesis must be forced intraday — the evidence and mechanism (a macro-co-movement regime) point to
  a multi-day timescale, not an intraday one.

## 3. Construction (frozen)

- **Corpus**: MNQ daily closes (from `build_fully_corrected_profile`'s corrected trading-day construction),
  2020-2023 development block, plus daily closes for SMH, N225 (`data/intl_indices/n225_daily_2020_2023.csv`),
  GDAXI (`data/intl_indices/gdaxi_daily_2020_2023.csv`) — all already-acquired project data, no new acquisition.
- **Correlation regime signal**: `reg(t)` = 20-trading-day rolling Pearson correlation between MNQ's own daily
  returns and the equal-weighted average of the three basket assets' own daily returns, computed causally
  (using only data through day t, no look-ahead).
- **Momentum signal**: `mom(t)` = sign of MNQ's trailing 5-trading-day cumulative return ending at day t.
- **Target**: `fwd(t)` = MNQ's 5-trading-day forward return starting at day t.
- **Direction-aligned return**: `aligned(t) = mom(t) * fwd(t)` — the return realized in the direction momentum
  predicted (positive if momentum correctly anticipated the forward move, regardless of which direction).
- **Regime split**: `reg(t)` compared against its own **median** across the full available sample (a straight
  median split — the simplest possible threshold, chosen to avoid any percentile-tuning ambiguity).
- **Sampling for bet independence**: evaluated on **non-overlapping 5-trading-day windows** (day 0, 5, 10, 15,
  ... of the available sample) rather than every trading day, since daily-sampled 5-day-lookback/5-day-forward
  windows would overlap heavily with their neighbors — a fixed, mechanical, non-tunable sampling frequency
  (every 5th trading day), not signal-triggered or otherwise data-snooped.
- **Significance test**: `block_bootstrap_mean`, block_size=1, n_bootstrap=5000, seed=0, applied to the
  `aligned(t)` values within the HIGH-correlation-regime subset (the primary test) — identical tool used
  throughout this project's MNQ track. The LOW-correlation-regime subset's own result is reported descriptively,
  for contrast, and does not itself gate the decision (avoiding a second formal hypothesis test bundled into one
  trial).

## 4. Decision rule (frozen)

- **Primary test**: within the HIGH-correlation-regime (`reg(t)` > sample median) subset, is
  `mean(aligned(t))` significant (`p < 0.05`, positive) and material (`> 2.0 MNQ points`, H_S's established
  convention)?
- **SUPPORTED** if the primary test passes. **NOT SUPPORTED** otherwise. No threshold, window length, or
  construction choice will be altered after results are seen.

## 5. What would make this genuinely interesting vs. genuinely uninteresting

A SUPPORTED result — momentum working specifically in the high-correlation regime — would be a genuinely new,
independent finding: unlike H_S (a reversion mechanism, level-based), this would be a **momentum** mechanism,
**regime-conditional**, using a **cross-asset input never before used as an HTF gate**, and a naturally different
correlation structure from H_S's own signals (Value-Area-breakdown weeks vs correlation-regime weeks need not
coincide) — a candidate for genuine portfolio diversification value if it holds up. A NOT SUPPORTED result is a
clean, informative negative — cross-asset correlation regime does not meaningfully condition MNQ's own
multi-day momentum in this sample.

## 6. Variant budget

Second trial under the v17.4-raised 75-trial ceiling (53/75 used before this trial, 22 remaining). Logged as
`hypothesis_id="H_DD_correlation_regime_momentum"`, phase 5.
