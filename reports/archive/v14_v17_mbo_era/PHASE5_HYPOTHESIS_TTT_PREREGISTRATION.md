# MNQ Phase 5 — Hypothesis TTT: Decisive Session-VWAP Cross Momentum, with VWAP Itself as a Small Natural Stop

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

Session VWAP (volume-weighted average price, accumulated from the session's own start) is a widely-used
institutional execution benchmark — many large orders are explicitly worked to beat or match it, and many
systematic strategies use it as a real-time reference for "fair value so far today." This project's own
already-tested Hypothesis L (VWAP-deviation reversion, NOT SUPPORTED, n=3522) tested whether *distance from*
VWAP predicts reversion *toward* it. **This trial tests the complementary, opposite-direction claim**: does a
**decisive cross THROUGH VWAP** (not a marginal, noise-level cross) predict short-horizon **continuation AWAY**
from it — the idea that a session's own price decisively moving from below to above its accumulated fair-value
benchmark (or vice versa) reflects a genuine shift in how the day's participants are valuing the instrument,
not noise. Genuinely distinct from Hypothesis L's own construction (deviation magnitude vs. a crossing event)
and from Hypothesis SSS (a completely different trigger — raw single-bar volatility expansion, not a VWAP
relationship, closed 2026-08-14 as a clean null).

**Named loser**: participants anchored to the pre-cross value perception, slow to update once the day's own
accumulated benchmark has been decisively broken — the same institutional-benchmark-adjustment story as the
broader VWAP literature.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: "VWAP crosses signal momentum" is a moderately well-known
practitioner heuristic — tested here with full rigor.

## 2. Data and construction, fixed in advance

- **VWAP**: `engine.features.session_vwap.session_cumulative_vwap` — already-built, already-validated
  (boundary-case-checked for Hypothesis L) full-session cumulative VWAP, reused verbatim, no new convention.
- **Signal window**: RTH only (09:30–16:00 ET) for signal generation and trading, matching this session's own
  established small-stop/1-minute convention (avoiding thin-session artifacts) — VWAP itself is still computed
  from the full session's own start (unchanged from Hypothesis L's own convention), only the *signal* is
  RTH-restricted.
- **Cross event**: the prior bar's close was on one side of VWAP, the current bar's close is on the other side.
- **Conviction filter**: `cross_magnitude` = the current bar's own distance from VWAP (`|close − vwap|`) —
  extreme subset: **top quartile** of this distance among all qualifying cross events in the **dev block only**
  (2020-2023), frozen before validation is touched (filters out marginal, single-tick crosses).
- **Direction**: long on an up-cross (close moves from below to above VWAP), short on a down-cross.
- **Entry**: at the OPEN of the bar immediately following the cross bar (avoiding same-bar lookahead).
- **Stop**: VWAP's own value AT THE CROSS BAR (frozen at signal time, not left to drift with VWAP on
  subsequent bars) — a small, natural, mechanism-derived stop (if price falls back through the very benchmark
  it just decisively crossed, the thesis is invalidated).
- **Exit**: whichever comes first — the stop is hit, OR 10 minutes have elapsed since entry (matching
  Hypothesis SSS's own disclosed, non-tuned holding horizon for direct comparability within this new small-
  stop/1-minute family).
- **Bet construction**: genuinely sequential (non-overlapping) from the start, same-day only (no overnight
  spillover), matching Hypothesis SSS's own established construction.
- **Split**: dev block 2020-2023, validation block 2024. **The 2025 one-shot holdout remains permanently
  spent** (Monday-RTH) and is not touched here.

## 3. Decision rule

**Gate 1 (dev block)**: block-bootstrap correlation(cross_magnitude, trade return) on the qualifying
(top-quartile) subset — must be POSITIVE and p<0.05.

**Gate 2 (dev block)**: sequential mean edge on the same qualifying trades, against a **0.5-point** materiality
floor (matching Hypothesis SSS's own convention for this short-horizon, tight-stop family — not the 2.0-point
floor used for daily-signal candidates).

**Gate 3 (validation block, 2024)**: same construction (frozen threshold), tested fresh on 2024.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 9 remaining. MNQ track: 96/105 before this trial, 97/105 after.
