# XAU/USD Track — Phase 5 — Hypothesis H48 Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** 49th of the XAU/USD track's declared 50-trial variant budget (48/50 used before this trial; 1 remaining after).

---

## 1. Mechanism and motivation

**Intraday (short-horizon) Bollinger-Band mean-reversion.** This track has already tested reversion at the daily horizon (H4, large-move reversion — falsified, wrong-signed), the weekly horizon (H21, weekend-gap continuation/reversion — falsified, underpowered; H33, weekly return short-term reversal — falsified, wrong-signed), and a spread-driven microstructure reversion (H1, spread-spike reversion — falsified). **None of these tested a genuine short-horizon (intraday, sub-hourly) price-extension mean-reversion construction** — the natural gap this hypothesis fills.

**Sourced from this project's own Kathy Lien Research Foundation study** (`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`, RESEARCH_RULES.md 0.15/0.24 point 6) — a rank-6 hypothesis-generation source, never an authority (0.12). Boris Schlossberg's own dedicated gold-scalping live-trading sessions repeatedly and directly assert, as a stated primary claim, that **gold's dominant regime at short (scalping) timeframes is mean-reversion, not trend** ("Master Gold Scalping LIVE," v17.54 revision-log entry: *"gold's dominant regime is mean-reversion, not trend, stated repeatedly and directly by Boris"*) — a claim genuinely distinct from, and untested by, this track's own already-closed daily/weekly reversion hypotheses, all of which examined a materially coarser horizon.

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: short-horizon momentum-chasing participants (stop-driven algorithmic flow, retail scalpers extrapolating a brief extension) who buy/sell into a short-term price extension are the structural losers once that extension mean-reverts, consistent with well-documented short-horizon FX/commodity microstructure literature on transitory price impact and liquidity-provision reversion (the same general mechanism class already validated, though not cost-net, in this track's own H2 Asian-London session finding).

**Data**: XAU/USD 1-minute Dukascopy corpus, resampled to 5-minute bars — no new data needed (RESEARCH_RULES.md 0.11).

## 2. Construction, fixed in advance

- **Bars**: 5-minute (resampled from the canonical M1 corpus).
- **Bands**: 20-period rolling mean and standard deviation of the close, computed causally (no lookahead). Upper band = mean + 2×std; lower band = mean − 2×std.
- **Signal**: a bar whose own close touches or exceeds either band (upper or lower).
- **Predictor**: the signed distance from the relevant band at the signal bar (positive for an upper-band touch, negative for a lower-band touch — i.e., the raw deviation, signed by direction of the extension).
- **Target**: the forward 10-bar (50-minute) return from the signal bar's own close.
- **Test**: `block_bootstrap_correlation` between the signed predictor and the forward return, block_size=20 (matching this track's own convention of scaling block size to the signal's own overlap structure at intraday resolution — signals can occur in clusters).
- **Predicted sign**: **negative** — a positive (upper-band) deviation predicts a negative forward return (reversion down), and a negative (lower-band) deviation predicts a positive forward return (reversion up); a negative correlation between the signed predictor and the signed forward return captures this in one test.
- **Sample**: this track's own standard development block only (2003-05-05 to 2018-12-31), matching every prior XAU/USD hypothesis's own single-gate development-only testing convention — the validation block (2019-2022) and one-shot holdout (2023-2026) remain untouched.

## 3. Decision rule (matching this track's own established two-gate-in-one-block convention, e.g. H33)

**Gate 1 (statistical)**: PASS requires `p < 0.05` AND correctly signed (negative). Failure at Gate 1 means FALSIFIED (or FALSIFIED, wrong-signed, if significant but the wrong direction).

**Gate 2 (cost-net, only reached if Gate 1 passes)**: the mean signed edge return (predictor-direction-adjusted forward return) must exceed the mean worst-case round-trip spread cost (`engine/features/xauusd_cost_model.py`, this track's own established cost model) for Category C; otherwise Category B (real but not economically tradable).

**Mandatory DSR check**: per this track's own standing requirement (active since the 2026-08-10 DSR analysis), the logged, properly-signed strategy return series is deflated-Sharpe-checked against every other trial's own logged return series before any claim beyond a raw p-value is made.

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The band window (20 periods), band width (2×std), bar interval (5 minutes), forward horizon (10 bars), test method, predicted sign, and sample period are all frozen as of this document. This is this track's own second-to-last trial under the currently declared budget — 1 trial will remain after this one regardless of outcome.
