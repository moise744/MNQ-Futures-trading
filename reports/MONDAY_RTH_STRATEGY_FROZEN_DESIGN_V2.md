# Monday-RTH Minimal Strategy — Frozen Design V2 (stop redesign only, written before any result is computed)

**Status**: frozen. This is a single, targeted revision to `MONDAY_RTH_STRATEGY_FROZEN_DESIGN.md` (V1), per the
V1 backtest's own decision (§7: "(B) promising, requires redesign") and the owner's explicit instruction to
proceed with exactly the fix that decision specified. **Only the stop-loss rule changes. Every other rule from
V1 is unchanged**, to isolate the effect of the one identified, diagnosed flaw rather than re-tuning multiple
things at once.

## What changes, and why — restated precisely

V1's stop (2×ATR(14), where ATR was computed on **full-day** OHLC — Sunday-reopen-to-Monday-close-scale
ranges) was borrowed from H_S's own 5-trading-day-hold strategy, where a position has five full sessions'
worth of range to move against it before a 2×ATR stop should reasonably matter. This strategy holds for **one
RTH session only** — so the position only ever has one session's own range to work with, and a stop calibrated
to multi-day range is almost never reached (V1 result: 1 of 254 trades).

**The fix**: compute ATR on **RTH-only** daily bars (open/high/low/close restricted to 09:30–16:00 ET each day)
instead of full-day bars — the same Wilder ATR(14) formula, the same 2.0× multiplier, applied to inputs that
actually match this strategy's own single-session holding period. **Nothing else changes**: same period (14),
same multiplier (2.0), same formula, same causal (no-lookahead) convention. This is a surgical fix to the one
diagnosed mismatch (the *scale* of the input data), not a new round of parameter search — deliberately keeping
the period and multiplier fixed rather than also re-tuning them avoids conflating "fixing an identified
structural flaw" with "searching for whatever number performs best," which is exactly the distinction the
owner's own standing instruction (avoid fitting) requires holding onto.

## Unchanged from V1 (restated for completeness, not re-derived)

- Signal: every Monday (corrected trading-date sequence).
- Entry: long at RTH open (09:30 ET), unconditional.
- Exit: RTH close if not stopped; no separate profit target.
- Max hold: same session only, zero overnight exposure.
- Cost model: LOW/MEDIUM/HIGH (0.5/1.0/2.0pt RT), MEDIUM as primary.
- Sample: every Monday 2020-01-01 through 2024-12-31. 2025 holdout untouched.

## What this exercise is and is not (unchanged from V1)

Descriptive strategy-assembly work, not a new statistical test of the underlying raw effect and not a
deployment claim. Same A/B/C decision framework as V1.
