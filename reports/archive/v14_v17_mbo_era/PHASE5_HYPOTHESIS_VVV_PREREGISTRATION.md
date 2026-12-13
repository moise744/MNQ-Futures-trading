# MNQ Phase 5 — Hypothesis VVV: 3-Consecutive-Bar Directional Persistence Momentum with a Swing-Derived Tight Stop

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser)

This trial tests a mechanism genuinely distinct in *kind* from every candidate in this session's small-stop/
1-minute family so far: not a single-bar volatility trigger (SSS), not a VWAP-anchor crossing (TTT), not
order-flow imbalance (UUU), but **short-term directional persistence (positive autocorrelation) in the raw
sequence of 1-minute bar directions itself**. Three consecutive 1-minute bars all closing above their own open
(or all below) is the classic "momentum is building" signal — the claim is that this reflects a genuine
short-term trend forming (sustained, not random, buying or selling pressure), predicting continuation over the
following few minutes, distinct from the theoretically opposite "exhaustion/overextension" reading of the same
pattern (both are real, competing claims in the practitioner literature — this trial tests the momentum/
continuation claim specifically, the more commonly asserted of the two, not the exhaustion/reversion claim,
per RESEARCH_RULES.md 0.7's discipline against testing a claim only after seeing which sign a prior look favored — no
prior look at this specific construction has been taken this session).

**Named loser**: participants trading against an emerging short-term trend, slow to recognize a genuine
directional shift is underway versus ordinary noise.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: "N consecutive same-direction candles signal momentum" is
one of the most widely-taught technical-analysis heuristics that exists — tested here with full rigor, fully
expecting the staleness prior to be high, not assumed to work.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ continuous front-month, RTH only (09:30–16:00 ET), 1-minute bars — matching this session's
  own established small-stop/1-minute family convention.
- **Signal**: three consecutive 1-minute bars (bars i-2, i-1, i) where `close > open` for all three (an "up"
  streak) or `close < open` for all three (a "down" streak).
- **No magnitude filter, no threshold to freeze** — this is a genuinely binary, already-fully-specified signal
  (streak present or not), unlike this session's other small-stop/1-minute candidates which each needed a
  frozen dev-block-derived extreme-subset threshold. This removes one degree of freedom entirely rather than
  tuning it, a deliberately simpler design.
- **Direction**: long following an up-streak, short following a down-streak (the continuation/momentum claim).
- **Entry**: at the OPEN of the bar immediately following the third streak bar (bar i+1), avoiding same-bar
  lookahead.
- **Stop**: the 3-bar streak's own swing extreme — the LOW of bars i-2 through i if long, the HIGH if short — a
  small, natural, mechanism-derived stop (the recent short-term swing that defines the streak itself).
- **Exit**: whichever comes first — the stop is hit, OR 10 minutes have elapsed since entry (matching SSS/TTT/
  UUU's own disclosed, non-tuned holding horizon for direct comparability within this family).
- **Bet construction**: genuinely sequential (non-overlapping) from the start, same-day only (no overnight
  spillover).
- **Split**: dev block 2020-2023, validation block 2024. **The 2025 one-shot holdout remains permanently
  spent** (Monday-RTH) and is not touched here.

## 3. Decision rule

Since this signal has no magnitude/threshold parameter to correlate against (unlike this family's other three
candidates), Gate 1 is restated appropriately for a binary signal:

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE
and p<0.05 (this doubles as both the "does it work" and "is it material" gate for a binary signal, since there
is no continuous variable to correlate against a graded outcome).

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear a **0.5-point** materiality
floor (matching this family's own established convention).

**Gate 3 (validation block, 2024)**: same construction, tested fresh on 2024 — mean must be POSITIVE and
p<0.05.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 7 remaining. MNQ track: 98/105 before this trial, 99/105 after.
