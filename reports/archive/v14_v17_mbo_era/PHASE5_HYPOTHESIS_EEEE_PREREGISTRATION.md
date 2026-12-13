# MNQ Phase 5 — Hypothesis EEEE: 1-Minute Fast-Move (ATR-Scaled) Exhaustion Reversal

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6), and why this is a genuinely new, blind hypothesis

**Directly motivated by an emerging cross-hypothesis pattern this session, but NOT a re-specification of any
existing result.** Three genuinely distinct constructions this session — Hypothesis VVV (3-consecutive-bar
directional streak), Hypothesis YYY (single-bar dominant-wick rejection), and Hypothesis CCCC (volume-confirmed
directional bar) — each predicted short-horizon CONTINUATION and each was instead decisively, significantly
WRONG-SIGNED: all three found the market moving the *opposite* way, toward reversion. Per RESEARCH_RULES.md 0.7, none
of those three results may be directly repackaged into a new "reversion" claim using their own already-seen
signal and sign — this trial is a **genuinely new, independently-motivated construction**, blind to its own
result, built to test the *general idea* the pattern suggests (fast, aggressive short-horizon moves tend to
revert) using a signal that shares no construction logic with any of the three prior findings.

**What makes this construction different from every prior trial in this family**: VVV counted a *sequence* of
same-direction bars (a binary streak count); YYY measured *single-bar geometry* (wick dominance); CCCC used
*volume* confirmation; WWW/XXX used a *statistical band extension* (distance from a rolling mean, in standard
deviations). **This trial instead measures raw net directional *speed*** — how far price has moved over a
short multi-bar window, scaled by the instrument's own prevailing volatility (ATR) — a magnitude/exhaustion
concept distinct from all of the above (a bar can trigger this signal regardless of its own individual range,
wick shape, volume, or how many prior bars agreed in direction).

**Named loser (0.6)**: participants extrapolating a fast, still-accelerating short-term move (chasing the speed
of the move itself, not any single bar's shape) — an unusually large net price change relative to the
instrument's own typical volatility over just a few minutes is classic overextension/exhaustion territory,
plausibly followed by at least a partial reversion as the aggressive flow that produced it is absorbed.

**Staleness gate acknowledgment**: "fast moves overextend and revert" is a well-known technical concept —
tested here with an appropriately low prior, same posture as this family's other technical-analysis-adjacent
trials, and specifically motivated by this session's own three independent reversal findings rather than
popularity alone.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ continuous front-month, RTH only (09:30–16:00 ET), 1-minute bars — matching this session's
  established small-stop/1-minute family convention.
- **Volatility scale**: causal 20-period (20-minute) ATR (`high-low` range, rolling mean, no shift needed since
  it uses only bars up to and including the current one) — the same ATR construction already established and
  reused across XXX/AAAA.
- **Fast-move measure**: the bar's own net 5-minute price change, `close[i] - close[i-5]`.
- **Signal**: `|close[i] - close[i-5]| >= 3.0 * ATR20[i]` — a net 5-minute move at least 3× the instrument's own
  prevailing 1-minute-bar volatility, a standard, round, non-tuned multiplier (not selected by testing
  alternatives).
- **Direction**: FADE — short if the 5-minute net move was UP (`close[i] > close[i-5]`), long if it was DOWN.
- **Entry**: at the OPEN of the bar immediately following the signal bar (avoiding same-bar lookahead) —
  matching this family's established convention.
- **Stop**: the signal bar's own extreme in the direction being faded (its high if short, its low if long) —
  small, natural, mechanism-derived, same convention as the rest of this family.
- **Exit**: whichever comes first — the stop is hit, or 10 minutes have elapsed since entry (same disclosed,
  non-tuned holding horizon used throughout this family).
- **Gap guard (reused verbatim from Hypothesis BBBB/CCCC/DDDD's own already-fixed construction)**: skip any
  signal where the entry price is already past the nominal stop level at entry time.
- **Bet construction**: genuinely sequential (non-overlapping) from the start, same-day only.
- **Split**: dev block 2020-2023, validation block 2024. The 2025 one-shot holdout remains permanently spent
  (Monday-RTH) and is not touched here.

## 3. Decision rule

Binary signal (qualifies or not), no threshold to freeze (the 3.0× ATR multiplier and 5-minute lookback are
standard, round, non-tuned conventions fixed before any result is seen).

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE
and p<0.05.

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear this family's own **0.5-point**
materiality floor.

**Gate 3 (validation block, 2024)**: same construction, tested fresh on 2024 — mean must be POSITIVE and
p<0.05.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 8 remaining. MNQ track: 107/115 before this trial, 108/115 after.
