# MNQ Phase 5 — Hypothesis YYY: 1-Minute Single-Bar Rejection-Wick Reversal

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is a genuinely new hypothesis

**Why this is not a further tuning of the WWW/XXX Bollinger thread**: per RESEARCH_RULES.md 0.21's deprioritization
principle, two controlled trials in that exact family (WWW, XXX) is enough for now without a materially new
angle — this trial changes the underlying mechanism entirely, not the stop on an already-tested signal. It is
also **not a re-test of the already-closed Hypothesis I** (`PHASE5_HYPOTHESIS_I_PREREGISTRATION.md`,
"rejection-tail majority continuation"), despite superficial similarity — I operates at **daily** resolution,
counts a **majority of tail bars over a 10-day window**, and predicts **continuation** (a non-standard reading
developed from a specific source entry). This trial operates at **1-minute** resolution, uses a **single bar**
in isolation (no lookback window, no counting), and predicts **reversal** — the standard, classic candlestick
interpretation (a "hammer"/"shooting star": a long wick shows one side's attempt to extend price was firmly
rejected within the same bar, and the rejecting side is expected to keep control briefly afterward). Different
timeframe, different unit of signal, different predicted direction, and never before tested at intraday
resolution on this instrument — a genuinely new hypothesis under every one of 0.22's own reopening criteria,
not that reopening is even needed here since I's own frozen daily/continuation claim is untouched and unrelated.

**Named loser**: momentum-chasing participants (and stop-orders resting past the extreme) who pushed price to
the bar's own wick extreme and got filled there, immediately trapped when the bar's own close shows the move
was rejected within the same 60 seconds — the classic informational content of a long, rejected intrabar wick.

**Staleness gate acknowledgment**: hammer/shooting-star candlestick patterns are among the most famous retail
technical-analysis constructs in existence — tested here with an appropriately low prior, same posture as
WWW's own acknowledgment for Bollinger Bands.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ continuous front-month, RTH only (09:30–16:00 ET), 1-minute bars — matching this session's
  established small-stop/1-minute family convention.
- **Per-bar geometry**: `range = high - low`, `upper_wick = high - max(open, close)`,
  `lower_wick = min(open, close) - low`.
- **Signal (reused verbatim from the already-established Hypothesis I convention, not a new threshold)**: a bar
  qualifies as a **rejection bar** if one wick is ≥ 0.5× the bar's own range AND strictly larger than the
  opposite wick, and `range > 0`. A **bull-rejection bar** (long lower wick dominant) predicts upward reversal;
  a **bear-rejection bar** (long upper wick dominant) predicts downward reversal.
- **Direction**: FADE the wick (the standard hammer/shooting-star reading) — long on a bull-rejection bar,
  short on a bear-rejection bar.
- **Entry**: at the OPEN of the bar immediately following the rejection bar (avoiding same-bar lookahead) —
  matching this family's established convention.
- **Stop**: the rejection bar's own extreme in the direction being faded (its low if long, its high if short) —
  a small, natural, mechanism-derived stop, matching SSS/WWW/XXX's own convention (the level that was already
  rejected once is the natural invalidation point if revisited).
- **Exit**: whichever comes first — the stop is hit, or 10 minutes have elapsed since entry (same disclosed,
  non-tuned holding horizon used throughout this family).
- **Bet construction**: genuinely sequential (non-overlapping) from the start, same-day only.
- **Split**: dev block 2020-2023, validation block 2024. The 2025 one-shot holdout remains permanently spent
  (Monday-RTH) and is not touched here.

## 3. Decision rule

Binary signal (qualifies or not), no threshold to freeze (the 0.5×range dominance rule is reused verbatim from
Hypothesis I, not invented or tuned for this trial).

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE
and p<0.05.

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear this family's own **0.5-point**
materiality floor.

**Gate 3 (validation block, 2024)**: same construction, tested fresh on 2024 — mean must be POSITIVE and
p<0.05.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 4 remaining. MNQ track: 101/105 before this trial, 102/105 after.
