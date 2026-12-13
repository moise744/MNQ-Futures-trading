# MNQ Phase 5 — Hypothesis WWW: 1-Minute Bollinger Band Touch Mean-Reversion with a Small Band-Derived Stop

**Status: pre-registered, frozen before any result is computed.**

## 1. Mechanism (RESEARCH_RULES.md 0.6 — name the loser), and why this is a genuinely new hypothesis, not a reopening

Bollinger Band mean-reversion was already tested on MNQ, but **only at daily resolution** (20-day bands,
2020-2023 daily bars — `BOLLINGER_BAND_EVIDENCE_GATHERING.md`, cleanly disconfirmed, unstable sign across
horizons). This trial tests the same classic mean-reversion claim (price touching a statistically extended
band level marks where reversion pressure should dominate) at **1-minute resolution** with a **20-minute
band window** — a genuinely different timescale, never tested on this instrument, not a re-slice of the prior
daily-resolution result. **This is also independently motivated from, and a materially different construction
than, Hypothesis VVV** (3-consecutive-bar directional-persistence streaks) — VVV's own decisive reversal
finding is disclosed, not acted on (per RESEARCH_RULES.md 0.7, see `PHASE5_HYPOTHESIS_VVV_RESULTS.md`), and this trial
does not reuse VVV's own signal, trigger, or already-computed result in any way; it is a freshly and
independently pre-registered claim about a different, classic statistical-extension framework, tested blind.

**Named loser**: momentum-chasing participants buying/selling into a level that is already statistically
overextended relative to its own recent local distribution, without accounting for the band's own predictive
tendency to contain price.

**Staleness gate acknowledgment (RESEARCH_RULES.md 0.7)**: Bollinger Bands are among the most well-known retail
technical indicators in existence — tested here with an appropriately low prior, exactly as the project's own
daily-resolution test already stated for that construction.

## 2. Data and construction, fixed in advance

- **Universe**: MNQ continuous front-month, RTH only (09:30–16:00 ET), 1-minute bars — matching this session's
  own established small-stop/1-minute family convention.
- **Bands**: 20-period (20-minute) causal rolling mean and standard deviation of 1-minute closes, ±2 standard
  deviations — a standard, non-fitted Bollinger Band convention, computed fresh each day (resets at the start
  of each RTH session, no cross-day carryover, consistent with this family's own same-day-only convention).
- **Signal**: the current bar's own close touches or exceeds the upper band (≥ upper) or the lower band
  (≤ lower).
- **Direction**: FADE — short on an upper-band touch, long on a lower-band touch (the mean-reversion claim).
- **Entry**: at the OPEN of the bar immediately following the touch bar (avoiding same-bar lookahead).
- **Stop**: the touch bar's own opposite extreme (its high if short, its low if long) — a small, natural,
  mechanism-derived stop, matching this family's own established convention (SSS, TTT, VVV).
- **Exit**: whichever comes first — the stop is hit, OR 10 minutes have elapsed since entry (matching this
  family's own disclosed, non-tuned holding horizon).
- **Bet construction**: genuinely sequential (non-overlapping) from the start, same-day only.
- **Split**: dev block 2020-2023, validation block 2024. **The 2025 one-shot holdout remains permanently
  spent** (Monday-RTH) and is not touched here.

## 3. Decision rule

Binary signal (touch or no touch), no threshold to freeze — same simplified structure as VVV.

**Gate 1 (dev block)**: block-bootstrap mean of the qualifying (sequential) trade returns — must be POSITIVE
and p<0.05.

**Gate 2 (dev block)**: the same sequential mean, additionally required to clear a **0.5-point** materiality
floor.

**Gate 3 (validation block, 2024)**: same construction, tested fresh on 2024 — mean must be POSITIVE and
p<0.05.

SUPPORTED only if all three gates pass.

## 4. Variant budget

MNQ trial, spending 1 of 6 remaining. MNQ track: 99/105 before this trial, 100/105 after.
