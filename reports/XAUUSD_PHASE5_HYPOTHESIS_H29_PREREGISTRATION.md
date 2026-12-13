# XAU/USD Phase 5 — Hypothesis H29 Pre-Registration: Thin-Volume Large-Move Reversion (Amihud Illiquidity)

**Track:** XAU/USD. **Phase:** 5 — a genuinely new mechanism family (volume-conditioned liquidity, distinct
from H1's spread-based spike-event reversion), sourced from established market-microstructure literature
(Amihud 2002 illiquidity ratio), not manufactured. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md
0.20). Uses only already-owned XAU/USD Dukascopy minute data (resampled to daily) — no new acquisition.

## 1. Source, mechanism, and named loser

Amihud's (2002) illiquidity ratio (`|return| / volume`) is one of the most widely cited empirical liquidity
measures in finance: a large price move on thin trading volume indicates a temporary liquidity shock (few
participants absorbing the move, high price impact per unit traded) rather than a genuinely information-driven
repricing, and should be more likely to partially revert than an equally large move that occurred on heavy
volume (which more plausibly reflects real information being incorporated and should be more likely to persist
or continue). This is mechanistically distinct from H1 (a discrete spread-spike EVENT test, already falsified,
p=0.237) — this hypothesis uses a continuous, rolling, volume-based liquidity measure rather than a
spread-based event trigger, and compares two matched large-move groups (thin- vs heavy-volume) rather than
testing one event type in isolation.

**Named loser**: reactive traders who respond to a large price move without checking whether it was backed by
real participation (volume) — they buy into or sell into a thin-volume dislocation that a liquidity-provision-
aware trader recognizes as more likely to partially revert.

**Mandatory volume-data disclosure (RESEARCH_RULES.md 0.3, restated here per its own "every time volume is used"
requirement)**: Dukascopy's `volume` column is Dukascopy's own feed-specific, indicative activity measure on
its own liquidity pool — NOT consolidated, market-wide XAU/USD volume, because XAU/USD is OTC and has no single
tape. This hypothesis explicitly reasons about *this feed's own* relative activity level (a thin/heavy
classification relative to the feed's own trailing history), not "the market's" true volume — a legitimate use
under 0.3's stated middle-ground standard, not a claim that this project can observe true consolidated demand.

## 2. Construction — frozen, no parameter search

1. Resample the canonical M1 corpus to daily bars (`engine.xauusd_corpus.resample(df, "1D")`) — open/high/low/
   close and summed daily volume, per the existing resampler's documented convention.
2. `daily_return[t] = close[t] - close[t-1]`.
3. `abs_return_pct[t]` = the trailing 252-trading-day (approx. 1 year) **causal** percentile rank of
   `abs(daily_return[t])` (computed using only the 252 days strictly before and including day `t`, matching
   H26's own `causal_percentile_rank` construction — no future data).
4. `volume_pct[t]` = the same trailing-252-day causal percentile rank of `volume[t]`.
5. **Group A (thin-volume large move)**: `abs_return_pct[t] >= 0.75` AND `volume_pct[t] <= 0.25`.
6. **Group B (heavy-volume large move, comparison only)**: `abs_return_pct[t] >= 0.75` AND `volume_pct[t] >=
   0.75`.
7. `signed_edge_return[t] = -sign(daily_return[t]) * daily_return[t+1]` for each event in Group A — positive
   values confirm the predicted thin-volume reversion.
8. No overlapping-window bet-independence issue: each event's forward return window is exactly one trading
   day (`t+1`), and two events on adjacent days `t` and `t+1` use non-overlapping forward windows (`t+1` and
   `t+2` respectively) — same reasoning already established for H23's daily-horizon events.

## 3. Sample period

**2008-01-01 → 2018-12-31** — matching H1's own established convention for volume/liquidity-sensitive
constructs on this corpus (Phase 2's own documented pre-2008 liquidity-ramp finding), not this track's full
2003 start.

## 4. Statistical test and decision rule — sign-gated per the H4 lesson

**Gate 1 (primary)**: `block_bootstrap_mean(signed_edge_return for Group A, block_size=3, n_bootstrap=2000,
seed=0)` vs. null=0. Requires both p<0.05 **and** a positive mean.

**Descriptive-only, non-gating comparison**: the same construction applied to Group B (heavy-volume large
moves) — reported to check whether the predicted asymmetry (thin-volume reverts, heavy-volume does not) is
actually present, not itself a second gated test.

**Gate 2** (only if Gate 1 passes): mean `signed_edge_return` (Group A) vs. mean worst-case round-trip spread
cost (`round_trip_spread_cost_points`, `WORST_CASE_INFLATION=1.0`, using the event day's and next day's own
spread, identical convention to prior hypotheses).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

**DSR check mandatory**, against the full cumulative trial population (29 trials once logged).

## 5. Variant-budget logging

`hypothesis_id="XAU_H29_thin_volume_reversion"`, phase 5, trial 29 of the declared 50.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different percentile threshold, a different lookback window, a different forward horizon, or promoting the
Group A/B *difference* itself to a gated statistic (rather than Group A alone, descriptively compared to Group
B) would each be a new, separately-logged variant — not pursued here without a fresh, independent
justification.
