# MNQ Phase 5 — Hypothesis BBBB: 1-Minute Round-Number-Level Bounce/Reversal, Small Bar-Derived Stop

**Status: pre-registered, frozen before any result is computed. This is the MNQ track's LAST remaining
variant-budget trial (104/105 used before this trial) — spent deliberately, not reflexively, per the
conclusion of `DISCOVERY_2022_REGIME_CHARACTERIZATION.md` that no further point-estimate variant of the
already-tested Bollinger/wick/body family was well-motivated with the current data.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is the best-motivated remaining candidate

**This is not a new, speculative construct — it directly operationalizes a real, already-replicated finding
from this project's own MBO microstructure research (v14 cycle), never yet tested as a formal, fully-powered
1-minute OHLCV dev/validation trial**: Hypothesis H7a (`PHASE5_H7_ROUND_NUMBER_RESULTS.md`) found that
round-number MNQ price levels (multiples of 10.0 index points, the exact convention reused verbatim below) show
a **larger resting order-book queue at the instant of promotion than non-round levels, on all four days
tested, all statistically significant (p≤0.007)** — the cleanest, most consistently replicating microstructure
result of that entire research cycle. The natural follow-on question — does this translate into an observable
short-horizon price reaction (a bounce/reversal, since a larger resting queue implies more liquidity available
to absorb an approaching move) — was only ever tested as **H7c, on 4 days of MBO data, and came back
inconclusive** (directionally suggestive on 3 of 4 days, did not meet its own pre-registered significance bar).
**This trial is the first attempt to test that same underlying question properly**: at 1-minute OHLCV
resolution, with genuine dev(2020-2023)/validation(2024) gates, and at a sample size orders of magnitude larger
than H7c's 4-day MBO sample — exactly the kind of well-powered follow-up this project's own reopening policy
(RESEARCH_RULES.md 0.22, "data mismatch" and "timeframe mismatch") anticipates, though formally this is a fresh Phase 5
hypothesis (H7/H7c's own daily/MBO-scope results are untouched and not reopened), not a reopening.

**Named loser (0.6)**: momentum/breakout participants pushing price directionally through a round-number level,
unaware that level attracts unusually large resting liquidity (H7a's own already-confirmed finding on this
exact instrument) — that liquidity is well-positioned to absorb the move and produce a short-term reversal back
across the level, trapping the breakout-side participants who entered expecting continuation.

**Staleness gate acknowledgment**: round-number/psychological-level "battleground" behavior is a well-known
concept in discretionary trading — but here it is not tested on the strength of that popularity, it is tested
because this project's own prior, independent MBO research already found the specific structural precursor
(larger resting queues at round levels) on this specific instrument, materially raising the prior above the
generic staleness baseline this project applies to a purely popularity-motivated claim.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ continuous front-month, RTH only (09:30–16:00 ET), 1-minute bars — matching this session's
  established small-stop/1-minute family convention.
- **Round-number level definition (reused verbatim from H7a, not a new threshold)**: any price that is a
  multiple of **10.0 index points**.
- **Signal**: a bar's `open` and `close` fall on different sides of a round-number boundary — i.e.,
  `floor(open/10) != floor(close/10)` — meaning the bar's own directional move crossed a round-number level
  within that single minute (a genuine directional cross, not merely a high/low wick touch).
- **Direction**: FADE the cross (the "absorbed breakout" reading) — if the bar moved UP and crossed a level
  (`close > open`), predict reversal DOWN (short); if the bar moved DOWN and crossed a level (`close < open`),
  predict reversal UP (long).
- **Entry**: at the OPEN of the bar immediately following the signal bar (avoiding same-bar lookahead) —
  matching this family's established convention.
- **Stop**: the signal bar's own extreme in the direction being faded (its low if long — i.e., the extreme of
  the downward move being faded — its high if short) — small, natural, mechanism-derived, same convention as
  SSS/WWW/YYY.
- **Exit**: whichever comes first — the stop is hit, or 10 minutes have elapsed since entry (same disclosed,
  non-tuned holding horizon used throughout this family).
- **Bet construction**: genuinely sequential (non-overlapping) from the start, same-day only.
- **Split**: dev block 2020-2023, validation block 2024. The 2025 one-shot holdout remains permanently spent
  (Monday-RTH) and is not touched here.

## 3. Decision rule

Binary signal (crosses a round-number level or not), no threshold to freeze (the 10-point round-number
convention is reused verbatim from H7a's own already-established definition).

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE
and p<0.05.

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear this family's own **0.5-point**
materiality floor.

**Gate 3 (validation block, 2024)**: same construction, tested fresh on 2024 — mean must be POSITIVE and
p<0.05.

SUPPORTED only if all three gates pass. This is the MNQ track's last budgeted trial for the foreseeable
future — any further new MNQ hypothesis after this one requires the owner's own explicit decision to raise the
105-trial ceiling again, per this project's own established precedent (exercised six times this cycle).

## 4. Variant budget

MNQ trial, spending the last of 1 remaining. MNQ track: 104/105 before this trial, **105/105 (fully exhausted)
after**.
